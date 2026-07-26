from models.network_object import NetworkObject


class ObjectExtractor:


    def extract(self, sections):

        objects = []

        for section in sections:

            obj = self._identify_object(section)

            if obj:
                objects.append(obj)

        return objects



    def _identify_object(self, section):

        header = section.header.lower()


        if header.startswith("router bgp"):

            return self._extract_bgp(section)


        if header.startswith("interface"):

            return self._extract_interface(section)


        if header.startswith("route-map"):

            return self._extract_route_map(section)


        if header.startswith("ip prefix-list"):

            return self._extract_prefix_list(section)


        return None


    def _extract_bgp(self, section):

        bgp = NetworkObject(
            "BGP_PROCESS",
            section.header
        )


        for line in section.lines:

            if line.strip().startswith("neighbor "):

                parts = line.strip().split()

                neighbor = parts[1]

                if (
                "neighbor" not in bgp.attributes
                or neighbor not in bgp.attributes["neighbor"]
                ):

                    bgp.add_attribute(
                    "neighbor",
                    neighbor
                )

        return bgp

    
    def _extract_interface(self, section):

        interface = NetworkObject(
        "INTERFACE",
        section.header
        )


        for line in section.lines:

            if "ip address" in line:

                interface.add_attribute(
                    "ip_address",
                    line.strip()
                )

                parts = line.strip().split()

                interface.add_attribute(
                    "ip_details",
                    {
                        "ip": parts[2],
                        "mask": parts[3]
                    }
                )


            if "description" in line:

                interface.add_attribute(
                "description",
                line.strip()
                )


        return interface

    def _extract_route_map(self, section):

        route_map = NetworkObject(
        "ROUTE_MAP",
        section.header
    )


        for line in section.lines:

            if line.strip():
                route_map.add_attribute(
                "statement",
                line.strip()
            )
        return route_map


    def _extract_prefix_list(self, section):

        prefix = NetworkObject(
        "PREFIX_LIST",
        section.header
        )


        return prefix