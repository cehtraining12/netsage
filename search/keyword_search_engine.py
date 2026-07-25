"""from output.search_result import SearchResult


class KeywordSearchEngine:

    def search(self, keyword, sections):

        result = SearchResult()

        keyword = keyword.lower()

        for section in sections:

            # Search section header
            if keyword in section.header.lower():

                result.configuration.append(
                    section.header
                )

            # Search child lines
            for line in section.lines:

                if keyword in line.lower():

                    result.configuration.append(line)

        return result
    
"""

from output.search_result import SearchResult


class KeywordSearchEngine:

    def search(self, keyword, sections):

        result = SearchResult()

        keyword = keyword.lower()

        for section in sections:

            header_match = keyword in section.header.lower()

            matching_lines = []

            for line in section.lines:

                if keyword in line.lower():
                    matching_lines.append(line)


            if header_match or matching_lines:

                result.configuration.append(section.header)

                for line in matching_lines:
                    result.configuration.append(line)

        return result