from models.relationship import Relationship
import ipaddress


class RelationshipRules:


    def find_bgp_interface_relationships(
        self,
        objects
    ):

        relationships = []


        interfaces = [
            obj for obj in objects
            if obj.object_type == "INTERFACE"
        ]


        bgps = [
            obj for obj in objects
            if obj.object_type == "BGP_PROCESS"
        ]


        for bgp in bgps:

            neighbors = bgp.attributes.get(
                "neighbor",
                []
            )


            for neighbor in neighbors:

                for interface in interfaces:

                    ip_details = interface.attributes.get(
                        "ip_details",
                        []
                    )


                    for address in ip_details:

                        network = ipaddress.ip_network(
                            f"{address['ip']}/{address['mask']}",
                            strict=False
                        )


                        if ipaddress.ip_address(neighbor) in network:

                            relationships.append(
                                Relationship(
                                    bgp.name,
                                    "CONNECTED_TO",
                                    interface.name,
                                    {
                                        "neighbor": neighbor,
                                        "interface_ip": address["ip"],
                                        "mask": address["mask"]
                                    }
                                )
                            )


        return relationships