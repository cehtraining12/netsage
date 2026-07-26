class Relationship:


    def __init__(
        self,
        source,
        relation,
        target
    ):

        self.source = source
        self.relation = relation
        self.target = target


    def __str__(self):

        return (
            f"{self.source} "
            f"--{self.relation}--> "
            f"{self.target}"
        )