class NetworkObject:

    def __init__(
        self,
        object_type,
        name
    ):

        self.object_type = object_type
        self.name = name

        self.attributes = {}

        self.children = []

        # Preserve original CLI configuration
        self.config_lines = []


    def add_attribute(
        self,
        key,
        value
    ):

        if key not in self.attributes:
            self.attributes[key] = []

        self.attributes[key].append(value)


    def add_child(
        self,
        child
    ):

        self.children.append(child)