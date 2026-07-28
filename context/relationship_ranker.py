class RelationshipRanker:


    def rank(
        self,
        relationships
    ):

        ranked = []


        grouped = {}


        for relationship in relationships:

            key = (
                relationship.source,
                relationship.relation
            )


            if key not in grouped:

                grouped[key] = []


            grouped[key].append(
                relationship
            )


        for key, items in grouped.items():

            items.sort(
                key=lambda x:
                self.score(
                    x
                ),
                reverse=True
            )

            ranked.extend(items)


        return ranked



    def score(
        self,
        relationship
    ):

        confidence = relationship.metadata.get(
            "confidence"
        )


        if confidence == "HIGH":

            return 2


        if confidence == "MEDIUM":

            return 1


        return 0