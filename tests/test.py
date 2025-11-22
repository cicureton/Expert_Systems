from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def test_premium_ultrabook():
    facts = ['budget_high', 'portable', 'long_battery']

    rules = load_rules(KB_PATH)
    engine = ForwardChainingEngine(rules)
    engine.assert_facts(facts)
    engine.run()
    
    conclusions = engine.conclusions()
    assert 'premium_ultrabook' in conclusions['recommendations']