import json
import jsonschema

from dataclasses import dataclass, field
from typing import List, Optional

from pydantic import BaseModel, Field

# Define your JSON schema
# json_schema = {
#     # ... Your JSON schema here ...
# }

with open("test.json", 'r') as json_file:
    # Load the JSON data from the file into a Python dictionary
    json_schema = json.load(json_file)

# json_schema = "".join(open().readlines())
print(json_schema)

# Create a validator
validator = jsonschema.validators.validator_for(schema=json_schema)
schema_validator = validator(json_schema)


# Define a class generator function
# def generate_classes(schema, class_name="Root"):
#     if schema.get("type") == "object":
#         class_definition = f"class {class_name}:\n"
#         for property_name, property_schema in schema.get("properties", {}).items():
#             property_type = property_schema.get("type")
#             if property_type == "object":
#                 nested_class_name = property_name.capitalize()
#                 class_definition += f"    {property_name}: {nested_class_name} = {nested_class_name}()\n"
#                 class_definition += generate_classes(property_schema, nested_class_name)
#             elif property_type == "array":
#                 # Handle arrays as needed
#                 pass
#             else:
#                 class_definition += f"    {property_name}: {property_type} = None\n"
#         return class_definition



def generate_dataclass(schema, class_name="Data"):
    class_dict = {}
    for property_name, property_schema in schema.get("properties", {}).items():
        property_type = property_schema.get("type")
        if property_type == "object":
            nested_class_name = property_name.capitalize()
            generate_dataclass(property_schema, nested_class_name)
            class_dict[property_name] = (nested_class_name, None)
        elif property_type == "array":
            # Handle arrays as needed
            pass
        else:
            # Set the type directly as a Pydantic Field
            class_dict[property_name] = (Field(None, description=f"Type: {property_type}"), None)

    # Dynamically create the data class using pydantic
    data_class = type(class_name, (BaseModel,), class_dict)
    globals()[class_name] = data_class


# # Generate the class hierarchy
# class_hierarchy_code = generate_classes(json_schema)
# print(class_hierarchy_code)



# Function to create data classes recursively
# def generate_dataclass(schema, class_name="Data"):
#     if schema.get("type") == "object":
#         fields = []
#         for property_name, property_schema in schema.get("properties", {}).items():
#             property_type = property_schema.get("type")
#             if property_type == "object":
#                 nested_class_name = property_name.capitalize()
#                 fields.append((property_name, nested_class_name))
#                 generate_dataclass(property_schema, nested_class_name)
#             elif property_type == "array":
#                 # Handle arrays as needed
#                 pass
#             else:
#                 fields.append((property_name, property_type))
#
#         # Create the data class dynamically
#         globals()[class_name] = dataclass
#         globals()[class_name] = dataclass(globals()[class_name], repr=False)
#         for field_name, field_type in fields:
#             setattr(globals()[class_name], field_name, field(default=None, metadata={"type": field_type}))



def generate_dataclass(schema, class_name="Data"):
    class_dict = {}
    for property_name, property_schema in schema.get("properties", {}).items():
        property_type = property_schema.get("type")
        if property_type == "object":
            nested_class_name = property_name.capitalize()
            generate_dataclass(property_schema, nested_class_name)
            class_dict[property_name] = (nested_class_name, None)
        elif property_type == "array":
            # Handle arrays as needed
            pass
        else:
            class_dict[property_name] = (property_type, None)

    # Dynamically create the data class using pydantic
    # globals()[class_name] = BaseModel.parse_obj(class_dict)
    data_class = type(class_name, (BaseModel,), class_dict)
    globals()[class_name] = data_class


generate_dataclass(json_schema)


# # Creating an instance of the generated data class
# data_instance = Data(
#     name="John",
#     age=30,
#     address=Address(
#         street="123 Main St",
#         city="Example City"
#     )
# )

# print(data_instance)
