from config.cisco_config_parser import CiscoConfigParser
from search.section_search_engine import SectionSearchEngine
from search.keyword_search_engine import KeywordSearchEngine
from search.QueryClassifier import queryClassifier
from search.search_coordinator import SearchCoordinator

config =""" 
!
router bgp 65001
 bgp router-id 1.1.1.1
 neighbor 10.1.1.1 remote-as 65002
 neighbor 10.1.1.1 description AWS Primary
!
interface Ethernet1/1
 description AWS Transit
!
"""

config_parser = CiscoConfigParser()

sections = config_parser.parse(config)

for section in sections:

    print("HEADER:", section.header)

    for line in section.lines:
        print("LINE:", line)

search_engine = SectionSearchEngine()

search = SearchCoordinator()

result = search.search(
    "router",
    sections
)

print("========== Keyword Search Result ==========")

for line in result.configuration:
    print(line)
