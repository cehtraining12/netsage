from config.cisco_config_parser import CiscoConfigParser
from search.section_search_engine import SectionSearchEngine
from search.keyword_search_engine import KeywordSearchEngine
from search.QueryClassifier import queryClassifier
from search.search_coordinator import SearchCoordinator
from context.context_engine import ContextEngine
from objects.object_extractor import ObjectExtractor


with open(
    "test_configs/Test_config.txt",
    "r"
) as file:

    config = file.read()


# Step 1: Parse configuration

config_parser = CiscoConfigParser()

sections = config_parser.parse(config)


# Step 2: Extract network objects

extractor = ObjectExtractor()

objects = extractor.extract(sections)


print("========== Extracted Objects ==========")

for obj in objects:

    print("TYPE:", obj.object_type)
    print("NAME:", obj.name)
    print("ATTRIBUTES:")

    if obj.children:

        print("CHILDREN:")

        for child in obj.children:

            print(
                " ",
                type(child).__name__,
                child.ip_address,
                child.remote_as
            )
    for key, value in obj.attributes.items():

        print(
            f"{key} = {value}"
        )

    print("----------------")


# Step 3: Build relationships

context_engine = ContextEngine()

relationships = context_engine.build_context(
    objects
)

from context.relationship_ranker import RelationshipRanker


ranker = RelationshipRanker()


relationships = ranker.rank(
    relationships
)


print()
print("========== Relationships ==========")


for relationship in relationships:

    print(
    f"{relationship.source} --{relationship.relation}--> {relationship.target}"
    )


    if relationship.metadata:

        print(
        "METADATA:",
        relationship.metadata
        )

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