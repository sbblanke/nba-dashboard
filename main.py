from nba_api.stats.static import teams

nba_teams = teams.get_teams()

print(f"Found {len(nba_teams)} NBA teams")
print("First team data:", nba_teams[0])

print("\nFirst 5 teams:")
for i in range(5):
    team = nba_teams[i]
    print(f"{team['abbreviation']}: {team['full_name']} (Founded: {team['year_founded']})")

print("\n" + "="*50)
print("Getting current season standings...")

from nba_api.stats.endpoints import leaguestandingsv3

standings = leaguestandingsv3.LeagueStandingsV3()
standings_data = standings.get_data_frames()[0]

print(f"Current standings (first 5 teams):")
print(standings_data[['TeamCity', 'TeamName', 'Record', 'PlayoffRank']].head())

print("\n" + "="*50)
print("PHASE 1 ANALYSIS: Interesting Findings")
print("="*50)

best_team_idx = standings_data['WINS'].idxmax()
best_team = standings_data.iloc[best_team_idx]

print(f"Best Record: {best_team['TeamCity']} {best_team['TeamName']}")
print(f"Record: {best_team['WINS']}-{best_team['LOSSES']} ({best_team['WinPCT']:.1%})")

print("\nTop 5 Team Win Percentages:")
top_5 = standings_data.head(5)
for i in range(5):
    team = top_5.iloc[i]
    print(f"{team['TeamCity']} {team['TeamName']}: {team['WINS']}-{team['LOSSES']} ({team['WinPCT']:.1%})")

print(f"\n Phase 1 Complete! First NBA data analyzer has been built!")