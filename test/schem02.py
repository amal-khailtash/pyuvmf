import yaml
import graphviz as gv


def draw_structural_model(yaml_file):
    dot = gv.Digraph()

    with open(yaml_file, "r") as f:
        yaml_data = f.read()

    yaml_data = yaml.safe_load(yaml_data)

    for entity in yaml_data["entities"]:
        print(entity)
        if 'name' in entity:
            node = dot.node(entity['name'], shape='box')
        else:
            print('The entity has no name.')

        if 'ports' in entity:
            for port in entity['ports']:
                dot.edge(node, port)
        else:
            print('The entity has no ports.')

    for connection in yaml_data["connections"]:
        dot.edge(connection[0], connection[1])

    dot.render("structural_model.png", format="png")


if __name__ == "__main__":
    draw_structural_model("schem02.yaml")
