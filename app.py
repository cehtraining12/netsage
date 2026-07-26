from config.cisco_config_parser import CiscoConfigParser
from search.section_search_engine import SectionSearchEngine
from search.keyword_search_engine import KeywordSearchEngine
from search.QueryClassifier import queryClassifier
from search.search_coordinator import SearchCoordinator

with open(
    "test_configs/router_config.txt",
    "r"
) as file:

    config = file.read()

config_parser = CiscoConfigParser()

sections = config_parser.parse(config)

from objects.object_extractor import ObjectExtractor


extractor = ObjectExtractor()

objects = extractor.extract(sections)


print("========== Extracted Objects ==========")


for obj in objects:

    print("TYPE:", obj.object_type)

    print("NAME:", obj.name)

    print("ATTRIBUTES:")

    for key, value in obj.attributes.items():

        print(
            key,
            "=",
            value
        )

    print("----------------")

"""
for section in sections:

    print("HEADER:", section.header)

    for line in section.lines:
        print("LINE:", line)

#####This block is for debugging#####        

#search_engine = SectionSearchEngine()



search = SearchCoordinator()

query = input("Enter search query: ")

result = search.search(
    query,
    sections
)

print("========== Keyword Search Result ==========")

for line in result.configuration:
    print(line)
"""