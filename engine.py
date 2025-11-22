from dataclasses import dataclass
from typing import List, Set, Dict, Any

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

    def assert_facts(self, initial: List[str]) -> None:
        """Store initial facts into the working memory."""
        self.facts.update(initial)

    def can_fire(self, rule: Rule) -> bool:
        """TODO: Return True if all antecedents are true and consequent not yet known."""
        
        antecedents_satisfied = all(a in self.facts for a in rule.antecedents)
        consequent_known = rule.consequent in self.facts 
        return antecedents_satisfied and not consequent_known

    def run(self) -> None:
        """TODO: Implement the forward chaining loop."""
        # while there are rules that can fire:
        #     select one rule (students decide tie-breaking)
        #     add its consequent to facts
        #     record in trace
        
        fired = True
        while fired:
            fired = False
            for rule in self.rules:
                if self.can_fire(rule):
                    self.facts.add(rule.consequent)
                    self.trace.append({
                        "rule_name": rule.name,
                        "antecedents": list(rule.antecedents),
                        "consequent":rule.consequent,
                        "priority": rule.priority
                    })
                    
                    fired = True
                    break

    def conclusions(self) -> Dict[str, List[str]]:
        """TODO: Return separated results (recommendations, specs, other facts)."""
        
        recommendations = []
        specs = []
        other_facts = []
        
        for f in sorted(self.facts):
            if f.startswith("recommend:"):
                recommendations.append(f.split("recommend:", 1)[1])
            elif f.startswith("spec"):
                specs.append(f.split("spec:", 1)[1])
            else:
                other_facts.append(f)
        return{
            "recommendations": recommendations, 
            "specs": specs,
            "other_facts": other_facts
        }
    