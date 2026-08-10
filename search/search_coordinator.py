from search.search_types import SearchType
from search.QueryClassifier import queryClassifier
from search.section_search_engine import SectionSearchEngine
from search.keyword_search_engine import KeywordSearchEngine
from context.context_engine import ContextEngine
from context.relationship_ranker import RelationshipRanker


class SearchCoordinator:

    def __init__(self):

        self.classifier = queryClassifier()
        self.section_engine = SectionSearchEngine()
        self.keyword_engine = KeywordSearchEngine()

        self.context_engine = ContextEngine()
        self.ranker = RelationshipRanker()


    def search(
        self,
        query,
        sections,
        objects
    ):

        # Step 1: Classify the query

        search_type = self.classifier.classify(
            query
        )


        # Step 2: Perform configuration search

        if search_type == SearchType.SECTION:

            result = self.section_engine.search(
                query,
                sections
            )


        elif search_type == SearchType.KEYWORD:

            result = self.keyword_engine.search(
                query,
                sections
            )


        else:

            return None


        # Step 3: Build relationships

        relationships = self.context_engine.build_context(
            objects
        )


        # Step 4: Rank relationships

        relationships = self.ranker.rank(
            relationships
        )


        # Step 5: Keep only relationships relevant to the query

        relationships = self._filter_relationships(
            relationships,
            query
        )


        # Step 6: Add relevant relationships to SearchResult

        result.related_configuration = relationships


        # Step 7: Return SearchResult

        return result


    def _filter_relationships(
        self,
        relationships,
        query
    ):

        filtered = []

        query = query.strip().lower()


        for relationship in relationships:

            metadata = relationship.metadata


            # Direct relationship to the searched value

            if (
                str(
                    metadata.get(
                        "neighbor",
                        ""
                    )
                ).lower()
                == query
            ):

                filtered.append(
                    relationship
                )

                continue


            if (
                str(
                    metadata.get(
                        "interface_ip",
                        ""
                    )
                ).lower()
                == query
            ):

                filtered.append(
                    relationship
                )

                continue


        return filtered

