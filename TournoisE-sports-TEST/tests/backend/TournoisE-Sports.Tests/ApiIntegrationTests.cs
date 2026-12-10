using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text;
using System.Text.Json;
using Esport.Application.DTOs;
using Microsoft.IdentityModel.Tokens;
using System.IdentityModel.Tokens.Jwt;

namespace TournoisE_Sports.Tests;

public sealed class ApiIntegrationTests : IAsyncLifetime
{
    private const string AdminEmail = "admin.integration@example.test";
    private const string AdminPassword = "AdminPass123!";
    private readonly TestApplicationFactory _factory = new();
    private HttpClient _client = null!;

    public async Task InitializeAsync()
    {
        await _factory.InitializeDatabaseAsync();
        _client = _factory.CreateClient();
    }

    public async Task DisposeAsync()
    {
        _client.Dispose();
        await _factory.DisposeAsync();
    }

    [Fact]
    public async Task GetGames_withoutToken_returnsUnauthorized()
    {
        using var response = await _client.GetAsync("/api/jeux");

        Assert.Equal(HttpStatusCode.Unauthorized, response.StatusCode);
    }

    [Fact]
    public async Task Login_withSeededAdmin_returnsJwtAndAdminRole()
    {
        using var response = await LoginAsync(AdminEmail, AdminPassword);
        using var body = JsonDocument.Parse(await response.Content.ReadAsStringAsync());
        var root = body.RootElement;

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
        var token = root.GetProperty("token").GetString();
        Assert.False(string.IsNullOrWhiteSpace(token));
        var principal = new JwtSecurityTokenHandler().ValidateToken(token, new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidIssuer = "EsportApi",
            ValidateAudience = true,
            ValidAudience = "EsportClient",
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(TestApplicationFactory.JwtSigningKey))
        }, out _);
        Assert.NotNull(principal.Identity);
        Assert.Equal(AdminEmail, root.GetProperty("email").GetString());
        Assert.Contains("Admin", root.GetProperty("roles").EnumerateArray().Select(role => role.GetString()));
        Assert.True(root.GetProperty("expires").GetDateTime() > DateTime.UtcNow);
    }

    [Fact]
    public async Task Login_withWrongPassword_returnsUnauthorized()
    {
        using var response = await LoginAsync(AdminEmail, "WrongPassword123!");

        Assert.Equal(HttpStatusCode.Unauthorized, response.StatusCode);
    }

    [Fact]
    public async Task Admin_canCreateGame_andReadItBack()
    {
        using var client = await CreateAuthenticatedClientAsync(AdminEmail, AdminPassword);
        using var createResponse = await client.PostAsJsonAsync("/api/jeux", new CreateJeuDto
        {
            Nom = $"Integration game {Guid.NewGuid():N}",
            Editeur = "Test Studio",
            Genre = "Test"
        });
        var responseBody = await createResponse.Content.ReadAsStringAsync();
        Assert.True(
            createResponse.StatusCode == HttpStatusCode.Created,
            $"Expected 201 Created, got {(int)createResponse.StatusCode}: {responseBody} {createResponse.Headers.WwwAuthenticate}");
        using var createdDocument = JsonDocument.Parse(responseBody);
        var created = createdDocument.RootElement;
        Assert.True(created.GetProperty("id").GetInt32() > 0);

        using var listResponse = await client.GetAsync("/api/jeux?page=1&pageSize=10");
        using var listBody = JsonDocument.Parse(await listResponse.Content.ReadAsStringAsync());

        Assert.Equal(HttpStatusCode.OK, listResponse.StatusCode);
        Assert.True(listBody.RootElement.GetProperty("totalCount").GetInt32() >= 5);
        Assert.Equal(1, listBody.RootElement.GetProperty("page").GetInt32());
        Assert.Equal(10, listBody.RootElement.GetProperty("pageSize").GetInt32());
        Assert.Contains(
            listBody.RootElement.GetProperty("items").EnumerateArray(),
            item => item.GetProperty("id").GetInt32() == created.GetProperty("id").GetInt32());
    }

    [Fact]
    public async Task RegisteredPlayer_canReadGames_butCannotCreateOne()
    {
        var email = $"player-{Guid.NewGuid():N}@example.test";
        using var registerResponse = await _client.PostAsJsonAsync("/api/auth/register", new RegisterRequest
        {
            Pseudo = "Test Player",
            Email = email,
            Password = "PlayerPass123!",
            ConfirmPassword = "PlayerPass123!"
        });
        Assert.Equal(HttpStatusCode.Created, registerResponse.StatusCode);

        using var client = await CreateAuthenticatedClientAsync(email, "PlayerPass123!");
        using var readResponse = await client.GetAsync("/api/jeux");
        using var createResponse = await client.PostAsJsonAsync("/api/jeux", new CreateJeuDto
        {
            Nom = $"Forbidden game {Guid.NewGuid():N}"
        });

        Assert.True(
            readResponse.StatusCode == HttpStatusCode.OK,
            $"Expected player read to succeed, got {(int)readResponse.StatusCode}: {await readResponse.Content.ReadAsStringAsync()} {readResponse.Headers.WwwAuthenticate}");
        Assert.Equal(HttpStatusCode.Forbidden, createResponse.StatusCode);
    }

    private Task<HttpResponseMessage> LoginAsync(string email, string password)
    {
        return _client.PostAsJsonAsync("/api/auth/login", new LoginRequest
        {
            Email = email,
            Password = password
        });
    }

    private async Task<HttpClient> CreateAuthenticatedClientAsync(string email, string password)
    {
        using var response = await LoginAsync(email, password);
        response.EnsureSuccessStatusCode();

        using var body = JsonDocument.Parse(await response.Content.ReadAsStringAsync());
        var token = body.RootElement.GetProperty("token").GetString();
        Assert.False(string.IsNullOrWhiteSpace(token));

        var client = _factory.CreateClient();
        client.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token);
        return client;
    }
}
