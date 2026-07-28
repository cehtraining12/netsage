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


            neighbors = getattr(
                bgp,
                "children",
                []
            )


            for neighbor in neighbors:


                neighbor_ip = neighbor.ip_address


                try:
                    neighbor_address = ipaddress.ip_address(
                        neighbor_ip
                    )

                except ValueError:
                    continue



                exact_match = None
                subnet_matches = []



                for interface in interfaces:


                    ip_details = interface.attributes.get(
                        "ip_details",
                        []
                    )


                    for address in ip_details:


                        interface_ip = address["ip"]
                        mask = address["mask"]


                        try:

                            interface_address = ipaddress.ip_address(
                                interface_ip
                            )


                            network = ipaddress.ip_network(
                                f"{interface_ip}/{mask}",
                                strict=False
                            )


                        except ValueError:

                            continue



                        # Exact interface IP match
                        if neighbor_address == interface_address:

                            exact_match = (
                                interface,
                                address
                            )


                        # Same subnet candidate
                        elif neighbor_address in network:

                            subnet_matches.append(
                                (
                                    interface,
                                    address
                                )
                            )



                #
                # Prefer exact match
                #
                if exact_match:


                    interface, address = exact_match


                    relationships.append(

                        Relationship(

                            bgp.name,

                            "CONNECTED_TO",

                            interface.name,

                            {
                                "neighbor": neighbor_ip,
                                "interface_ip": address["ip"],
                                "mask": address["mask"],
                                "confidence": "HIGH"
                            }

                        )

                    )


                #
                # If no exact match, use subnet
                #
                elif subnet_matches:


                    interface, address = subnet_matches[0]


                    relationships.append(

                        Relationship(

                            bgp.name,

                            "CONNECTED_TO",

                            interface.name,

                            {
                                "neighbor": neighbor_ip,
                                "interface_ip": address["ip"],
                                "mask": address["mask"],
                                "confidence": "MEDIUM"
                            }

                        )

                    )


        return relationships


    def find_route_map_prefix_relationships(
        self,
        objects
    ):

        relationships = []


        route_maps = [
            obj for obj in objects
            if obj.object_type == "ROUTE_MAP"
        ]


        prefix_lists = [
            obj for obj in objects
            if obj.object_type == "PREFIX_LIST"
        ]



        for route_map in route_maps:


            statements = route_map.attributes.get(
                "statement",
                []
            )



            for statement in statements:


                for prefix in prefix_lists:


                    prefix_name = prefix.name.split()[-1]


                    if prefix_name in statement:


                        relationships.append(

                            Relationship(

                                route_map.name,

                                "REFERENCES",

                                prefix.name

                            )

                        )


        return relationships