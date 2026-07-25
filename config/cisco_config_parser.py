from config.config_section import ConfigSection


class CiscoConfigParser:

    def __init__(self):
        pass

    def parse(self, config):

        sections = []

        current_section = None

        for line in config.splitlines():

            # Remove empty lines
            if not line.strip():
                continue

            # Ignore separators
            if line.strip() == "!":
                continue

            # New top-level section
            if not line.startswith(" "):

                current_section = ConfigSection(line)

                sections.append(current_section)

            else:

                if current_section:
                    current_section.lines.append(line)

        return sections