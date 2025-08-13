import graphviz as gv


class VHDLEntity:
    def __init__(self, name, ports):
        self.name = name
        self.ports = ports


class VHDLStructuralModel:
    def __init__(self, entities):
        self.entities = entities

    def draw(self, filename):
        dot = gv.Digraph()

        for entity in self.entities:
            node = dot.node(entity.name, shape="box")
            for port in entity.ports:
                dot.edge(node, port)

        dot.render(filename, format="png")


def main():
    entities = [
        VHDLEntity("adder", ["a", "b", "sum"]),
        VHDLEntity("multiplier", ["a", "b", "product"]),
    ]

    structural_model = VHDLStructuralModel(entities)
    structural_model.draw("structural_model.png")


if __name__ == "__main__":
    main()
