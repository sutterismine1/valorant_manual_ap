agents = ["Astra", "Breach", "Brimstone", "Chamber", "Clove", "Cypher", "Deadlock", "Fade", "Gekko", "Harbor", "Iso", "Jett", "KAY/O", "Killjoy", "Miks", "Neon", "Omen", "Phoenix", "Raze", "Reyna", "Sage", "Skye", "Sova", "Tejo", "Veto", "Viper", "Vyse", "Waylay", "Yoru"]
for agent in agents:
    print(f'''{{
    "name": "Get 20 kills across multiple matches as {agent}",
    "category": "Agent Mastery",
    "requires": "|{agent} Agent Unlock|"
}},
{{
    "name": "Get 40 kills across multiple matches as {agent}",
    "category": "Agent Mastery",
    "requires": "|{agent} Agent Unlock|"
}},
{{
    "name": "Get 60 kills across multiple matches as {agent}",
    "category": "Agent Mastery",
    "requires": "|{agent} Agent Unlock|"
}},''')