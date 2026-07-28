from context.relationship_rules import RelationshipRules


class ContextEngine:


    def __init__(self):

        self.rules = RelationshipRules()


    def build_context(
        self,
        objects
    ):

        relationships = []


        relationships.extend(
            self.rules.find_bgp_interface_relationships(
                objects
            )
        )            
        relationships.extend( 
            self.rules.find_route_map_prefix_relationships(objects)
        )
    
        return relationships