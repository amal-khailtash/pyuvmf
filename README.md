# pyuvmf
UVM Framework (UVMF) utilities and GUI experiments.

## Pydantic Model generation

```bash
$ pip install datamodel-code-generator
$ datamodel-codegen --input uvmf_schema-2023.1.json --input-file-type jsonschema --output uvmf_model_gen-NEW.py

$ pip install json-schema-to-pydantic
```

* https://github.com/abstractfactory/labs/blob/master/python/mvc/minimal.py
* https://github.com/abstractfactory/labs/blob/master/python/mvc/hierarchical.py