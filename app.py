from config.cisco_config_parser import CiscoConfigParser
from search.section_search_engine import SectionSearchEngine
from search.keyword_search_engine import KeywordSearchEngine
from search.QueryClassifier import queryClassifier
from search.search_coordinator import SearchCoordinator
from context.context_engine import ContextEngine
from objects.object_extractor import ObjectExtractor

# ============================================================
# Step 1: Read configuration
# ============================================================

with open(
    "test_configs/Test_config.txt",
    "r"
) as file:

    config = file.read()


# ============================================================
# Step 2: Parse configuration
# ============================================================

config_parser = CiscoConfigParser()

sections = config_parser.parse(
    config
)


# ============================================================
# Step 3: Extract network objects
# ============================================================

extractor = ObjectExtractor()

objects = extractor.extract(
    sections
)


# ============================================================
# Step 4: Search
# ============================================================

search = SearchCoordinator()

query = input(
    "Enter search query: "
)

result = search.search(
    query,
    sections,
    objects
)


# ============================================================
# Step 5: Display search result
# ============================================================

print()

print(
    "========== Search Result =========="
)

for line in result.configuration:

    print(line)


# ============================================================
# Step 6: Display related configuration
# ============================================================

print()

print(
    "========== Related Configuration =========="
)

for relationship in result.related_configuration:

    print(
        relationship.source,
        "--",
        relationship.relation,
        "-->",
        relationship.target
    )

    print(
        "METADATA:",
        relationship.metadata
    )

