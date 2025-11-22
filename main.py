from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
        
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
        
    if input("Is your budget high? (y/n): ").lower().startswith("y"):
        facts.append("budget_high")
        
    return facts

def main():
    rules = load_rules(KB_PATH)
    facts = collect_initial_facts()
    engine = ForwardChainingEngine(rules)
    engine.assert_facts(facts)
    engine.run()
    
    conclusions = engine.conclusions()
    
    print("\nRecommendations:")
    for r in conclusions["recommendations"]:
        print(r)
    
    print("\nFired rules:")
    for t in engine.trace:
        print(f"{t['rule_name']}")

if __name__ == "__main__":
    main()
