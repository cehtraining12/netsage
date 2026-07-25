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

            matched_lines = []

            # Check header
            if keyword in section.header.lower():
                matched_lines.append(section.header)

            # Check child lines
            for line in section.lines:

                if keyword in line.lower():

                    matched_lines.append(line)

            # If anything matched, include parent context
            if matched_lines:

                if section.header not in result.configuration:
                    result.configuration.append(section.header)

                for line in matched_lines:

                    if line != section.header:
                        result.configuration.append(line)

        return result