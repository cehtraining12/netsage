class Relationship:

    def __init__(
        self,
        source,
        relation,
        target,
        metadata=None
    ):

        self.source = source
        self.relation = relation
        self.target = target
        self.metadata = metadata or {}