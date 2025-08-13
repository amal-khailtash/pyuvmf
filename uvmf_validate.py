#!/bin/env python

import glob
import json
import jsonschema
import os
import yaml

from pprint import pprint


UVMF_HOME = os.environ.get("UVMF_HOME")

PATH1 = f"{UVMF_HOME}templates/python/examples/infact_yaml/"
PATH2 = f"{UVMF_HOME}templates/python/examples/yaml_files/"


# Define a custom validation function
def validate_yaml_data(data, schema):
    for key, value_type in schema.items():
        if key not in data:
            print(f"Error: Missing key '{key}' in YAML data")
            return False
        if not isinstance(data[key], value_type):
            print(f"Error: Key '{key}' should be of type {value_type.__name__}, but found {type(data[key]).__name__}")
            return False
    return True

yaml_files = glob.glob(PATH1 + "*.yaml") + glob.glob(PATH2 + "*.yaml")

# print(yaml_files)

# schema_uvmf = Schema(
#         {
#             'created': And(datetime.datetime),
#             'author': And(str),
#             'email': And(str),
#             'description': And(str),
#             Optional('tags'): And(str, lambda s: len(s) >= 0),
#             'setup': And(list),
#             'steps': And(list, lambda steps: all('=>' in s for s in steps), error='Steps should be array of string '
#                                                                                   'and contain "=>" to separate'
#                                                                                   'actions and expectations'),
#             'teardown': And(list)
#         }
#     )

# Load the schema
with open('uvmf_schema.yaml', 'r') as f:
    schema = yaml.safe_load(f)

# print("-" * 100)
# pprint(schema, width=900)

with open("uvmf_schema.json", "r") as f:
    schema = json.load(f)

# schema = {
#     "type": "object",
#     "properties": {
#         "uvmf": {
#             "type": "object",
#             "properties": {
#                 "interfaces": {
#                     "type": "object",
#                     "properties": {
#                         "clock": {
#                             "type": "string",
#                             "description": "Name of primary clock. Additional clocks must be added manually"
#                         },
#                         "reset": {
#                             "type": "string",
#                             "description": "Name of primary reset. Additional clocks must be added manually. If interface has no reset use 'dummy' and remove associated code from interface"
#                         },
#                         'parameters': {
#                             "type": "object",
#                             "properties": {
#                                 'name': {'type': 'string'},
#                                 'type': {'type': 'string'},
#                                 'value': {'type': 'string'},
#                             },
#                             'required': ['name', 'type']
#                         }
#                     },
#                     'required': ['clock', 'reset']
#                 }
#             },
#             'required': ['interfaces'],
#         }
#     },
#     'required': ['uvmf'],
# }

# "oneOf": [
#   { "type": "boolean", "default": "False" },
#   { "type": "string",  "default": "False" }
# ]


# print("-" * 100)
# pprint(schema)

# # Load the YAML file
# with open('data.yaml', 'r') as f:
#     data = yaml.safe_load(f)
#
# # Validate the YAML file against the schema
# if not schema.validate(data):
#     raise ValueError('Invalid YAML file')

with open('uvmf_data.yaml') as f:
    data = yaml.safe_load(f)

    # try:
    #     schema.validate(data)
    # except SchemaError as e:
    #     print(e)

    # # Validate the YAML data against the schema
    # if validate_yaml_data(data, schema):
    #      print("YAML data is valid according to the schema.")
    # else:
    #      print("YAML data is not valid according to the schema.")

    print("-" * 100)

    # Validate the YAML data with the JSON schema
    try:
        jsonschema.validate(instance=data, schema=schema)
        print("YAML file is valid!")

        print("-" * 100)
        pprint(data)
    except jsonschema.exceptions.ValidationError as err:
        print("YAML file is not valid. See error message below.")
        print(err.message)
        # print(err.relative_schema_path)
        # print(err.absolute_path)
        print(err.json_path)
        # print(err.path)
        # print(err)


for yaml_file in yaml_files:
    with open(yaml_file) as f:
        data = yaml.safe_load(f)

    print("-" * 100)
    print(f"Checking '{yaml_file}' ...")

    # Validate the YAML data with the JSON schema
    try:
        jsonschema.validate(instance=data, schema=schema)
        print("YAML file is valid!")
    except jsonschema.exceptions.ValidationError as err:
        print("YAML file is not valid. See error message below.")
        print(err.message)
        # print(err.relative_schema_path)
        # print(err.absolute_path)
        print(err.json_path)
        # print(err.path)
        # print(err)

# schema = {
# #   "type": "object",
# #   "properties": {
# #     "name": { "type": "string" },
# #     "address": {
# #       "type": "object",
# #       "properties": {
# #         "street": { "type": "string" },
# #         "city": { "type": "string" }
# #       },
# #       "required": ["street"]
# #     }
# #   },
# #   "required": ["name", "address"]

#     "type": "object",
#     "properties": {
#         'parameters': {
#             "type": "object",
#             "properties": {
#                 'name': {'type': 'string'},
#                 'type': {'type': 'string'},
#                 'value': {'type': 'string'},
#             },
#             'required': ['name', 'type']
#         }
#     }
# }

# data = {
#     # "name": "Amal",
#     # "address": {
#     #     "city": "A"
#     # }
#     "parameters": {
#         "name": "a",
#         "type": "b"
#     }
# }

# jsonschema.validate(instance=data, schema=schema)

