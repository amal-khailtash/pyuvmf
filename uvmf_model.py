import sys
import yaml
# from ruamel.yaml import YAML

from typing import Optional
from pydantic import BaseModel, Field, ValidationError, validator


class UvmfGlobal(BaseModel):
    header: str
    flat_output: bool
    vip_location: str
    interface_location: str
    environment_location: str
    bench_location: str
    elaborate_bfm_parameters: bool


class UvmfTopModel(BaseModel):
    global_: Optional[UvmfGlobal] = Field(alias="global")


class UvmfModel(BaseModel):
    uvmf: UvmfTopModel
    # id: int
    # name: str
    # age: int
    # email: Optional[str]  # Optional field

    # @validator("age")
    # def age_must_be_positive(cls, value):
    #     if value < 0:
    #         raise ValueError("Age must be a positive integer")
    #     return value


def main():
    """Main"""

    # Read YAML data from a file (replace 'your_data.yaml' with your YAML file)
    with open('uvmf_data.yaml', 'r') as yaml_file:
        yaml_data = yaml.safe_load(yaml_file)
        # yaml = YAML(typ='safe')   # default, if not specfied, is 'rt' (round-trip)
        # yaml.default_flow_style = False
        # yaml_data = yaml.load(yaml_file)


    try:
        # Validate the YAML data using your Pydantic model
        validated_data = UvmfModel(**yaml_data)
        print("Validation successful.")
        print("-" * 100)
        print(validated_data)
        print("-" * 100)
        print(validated_data.model_dump())
        print("-" * 100)
        print(validated_data.model_dump_json())
        print("-" * 100)
        yaml.dump(validated_data.model_dump(), sys.stdout)
        # print()
    except ValidationError as err:
        # Validation failed; print the validation errors
        print("Validation failed.")
        print(err)


    # data_with_comments = {
    #     "global": {
    #         "bench_location": "/path_to/.../bench_location",
    #         "elaborate_bfm_parameters": False,
    #         "environment_location": "/path_to/.../environment_location",
    #         "flat_output": True,
    #     },

    #     'username': 'my_user',
    #     'password': 'my_password',
    #     'port': 8080,

    #     # Comment for the 'username' field
    #     'username__comment': 'This is the username for authentication',

    #     # Comment for the 'password' field
    #     'password__comment': 'This is the password for authentication',

    #     # Comment for the 'port' field
    #     'port__comment': 'This is the port number for the service'
    # }

    # print("-" * 100)
    # # Serialize the data with comments to a YAML string
    # print(yaml.dump(data_with_comments, default_flow_style=False))


if __name__ == "__main__":
    main()

