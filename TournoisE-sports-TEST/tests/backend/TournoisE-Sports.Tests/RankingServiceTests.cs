using Moq;
using TournoisE_Sports.DTOs;
using TournoisE_Sports.Models;
using TournoisE_Sports.Repositories.Interfaces;
using TournoisE_Sports.Services;
using Match = TournoisE_Sports.Models.Match;

namespace TournoisE_Sports.Tests;

public sealed class RankingServiceTests
{
    [Fact]
    public async Task GetClassementAsync_ordersTeamsByPointsAndPointDifference()
    {
        var alpha = new Equipe { Id = 1, Nom = "Alpha" };
        var bravo = new Equipe { Id = 2, Nom = "Bravo" };
        var charlie = new Equipe { Id = 3, Nom = "Charlie" };
        var inscriptions = new[]
        {
            new Inscription { EquipeId = alpha.Id, Equipe = alpha },
            new Inscription { EquipeId = bravo.Id, Equipe = bravo },
            new Inscription { EquipeId = charlie.Id, Equipe = charlie }
        };
        var matchs = new[]
        {
            CreateFinishedMatch(alpha, bravo, alpha, 2, 1),
            CreateFinishedMatch(charlie, alpha, charlie, 2, 0),
            CreateFinishedMatch(bravo, charlie, bravo, 3, 0)
        };
        var service = CreateService(inscriptions, matchs);

        var classement = await service.GetClassementAsync(7);

        Assert.Equal(new[] { bravo.Id, alpha.Id, charlie.Id }, classement.Select(team => team.EquipeId));
        Assert.All(classement, team => Assert.Equal(3, team.Points));
        Assert.Equal(2, classement[0].DifferencePoints);
        Assert.Equal(1, classement[0].Victoires);
        Assert.Equal(1, classement[0].Defaites);
        Assert.Equal(2, classement[0].MatchsJoues);
        Assert.Equal(1, classement[0].Rang);
    }

    [Fact]
    public async Task GetClassementAsync_ignoresMatchesWithoutScores()
    {
        var alpha = new Equipe { Id = 1, Nom = "Alpha" };
        var bravo = new Equipe { Id = 2, Nom = "Bravo" };
        var inscriptions = new[]
        {
            new Inscription { EquipeId = bravo.Id, Equipe = bravo },
            new Inscription { EquipeId = alpha.Id, Equipe = alpha }
        };
        var matchs = new[]
        {
            new Match
            {
                EquipeAId = alpha.Id,
                EquipeBId = bravo.Id,
                EquipeA = alpha,
                EquipeB = bravo,
                Termine = true
            }
        };
        var service = CreateService(inscriptions, matchs);

        var classement = await service.GetClassementAsync(7);

        Assert.Equal(new[] { "Alpha", "Bravo" }, classement.Select(team => team.NomEquipe));
        Assert.All(classement, team =>
        {
            Assert.Equal(0, team.Points);
            Assert.Equal(0, team.MatchsJoues);
        });
    }

    private static RankingService CreateService(
        IEnumerable<Inscription> inscriptions,
        IEnumerable<Match> matchs)
    {
        var inscriptionRepository = new Mock<IInscriptionRepository>();
        inscriptionRepository
            .Setup(repository => repository.GetByTournoiAsync(7, It.IsAny<CancellationToken>()))
            .ReturnsAsync(inscriptions.ToList());

        var matchRepository = new Mock<IMatchRepository>();
        matchRepository
            .Setup(repository => repository.GetByTournoiTermineAsync(7, It.IsAny<CancellationToken>()))
            .ReturnsAsync(matchs.ToList());

        return new RankingService(inscriptionRepository.Object, matchRepository.Object);
    }

    private static Match CreateFinishedMatch(
        Equipe equipeA,
        Equipe equipeB,
        Equipe vainqueur,
        int scoreA,
        int scoreB)
    {
        return new Match
        {
            EquipeAId = equipeA.Id,
            EquipeA = equipeA,
            EquipeBId = equipeB.Id,
            EquipeB = equipeB,
            VainqueurId = vainqueur.Id,
            Vainqueur = vainqueur,
            ScoreEquipeA = scoreA,
            ScoreEquipeB = scoreB,
            Termine = true
        };
    }
}
