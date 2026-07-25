from output.search_result import SearchResult
from search.section_patterns import SECTION_PATTERNS


class SectionSearchEngine:

    def search(self, section, sections):

        result = SearchResult()

        pattern = SECTION_PATTERNS.get(section.lower())

        if not pattern:
            return result

        for config_section in sections:

            if config_section.header.startswith(pattern):

                result.configuration.append(
                    config_section.header
                )

                result.configuration.extend(
                    config_section.lines
                )

                break

        return result