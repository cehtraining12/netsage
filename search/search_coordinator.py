from search.search_types import SearchType
from search.QueryClassifier import queryClassifier
from search.section_search_engine import SectionSearchEngine
from search.keyword_search_engine import KeywordSearchEngine


class SearchCoordinator:

    def __init__(self):

        self.classifier = queryClassifier()
        self.section_engine = SectionSearchEngine()
        self.keyword_engine = KeywordSearchEngine()


    def search(self, query, sections):

        search_type = self.classifier.classify(query)


        if search_type == SearchType.SECTION:

            return self.section_engine.search(
                query,
                sections
            )


        elif search_type == SearchType.KEYWORD:

            return self.keyword_engine.search(
                query,
                sections
            )