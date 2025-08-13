[classDiagram](https://mermaid.js.org/syntax/classDiagram.html)

```mermaid
---
title: UVMF Class Hierarchy
---

classDiagram
    class sc_module

    class uvm_void

    class uvm_object {
        +create()
        +clone()
        +copy()
        +record()
        +compare()
        +print()
    }
    uvm_void <|-- uvm_object

    %% -----------------
    %% Component branch
    %% -----------------
    class uvm_report_object
    uvm_object <|-- uvm_report_object

    class uvm_report_handler
    uvm_report_object --* uvm_report_handler : has a

    class uvm_report_server
    uvm_report_handler <|-- uvm_report_server

    class uvm_component {
        +build_phase()
        +connect_phase()
        +run_phase()
    }
    uvm_report_object <|-- uvm_component
    sc_module <|-- uvm_component

    class uvm_root
    uvm_component <|-- uvm_root

    class uvm_phase
    uvm_root ..|> uvm_phase : friend

    class uvm_driver {
        +uvm_seq_item_pull_port
        +uvm_analysis_port
    }
    uvm_component <|-- uvm_driver

    class uvm_monitor
    uvm_component <|-- uvm_monitor

    class uvm_agent {
        +is_active
        +build_phase()
    }
    uvm_component <|-- uvm_agent

    class uvm_scoreboard
    uvm_component <|-- uvm_scoreboard

    class uvm_env
    uvm_component <|-- uvm_env

    class uvm_test
    uvm_component <|-- uvm_test

    %% -----------------
    %% UVMF
    %% -----------------
    class uvm_sequencer_base
    uvm_component <|-- uvm_sequencer_base

    class uvm_sequencer_param_base
    uvm_sequencer_base <|-- uvm_sequencer_param_base

    class uvm_sequencer
    uvm_sequencer_param_base <|-- uvm_sequencer

    class uvmf_driver_base
    uvm_driver <|-- uvmf_driver_base

    class uvmf_monitor_base
    uvm_monitor <|-- uvmf_monitor_base

    class uvmf_parameterized_agent
    uvm_agent <|-- uvmf_parameterized_agent

    class uvmf_scoreboard
    uvm_scoreboard <|-- uvmf_scoreboard

    class uvmf_environment_base
    uvm_env <|-- uvmf_environment_base

    class uvmf_test_base
    uvmf_test <|-- uvmf_test_base

    %% -----------------
    %% AMD (VCN)
    %% -----------------
    class amd_adapter_base_hdl
    uvm_component <|-- amd_adapter_base_hdl

    class amd_adapter_hdl
    amd_adapter_base_hdl <|-- amd_adapter_hdl

    class amd_adapter_hdl_base
    uvm_component <|-- amd_adapter_hdl_base

    class amd_adapter_base
    uvm_component <|-- amd_adapter_base

    class amd_driver_adapter
    amd_adapter_base <|-- amd_driver_adapter

    class amd_agent
    uvmf_parameterized_agent <|-- amd_agent

    class amd_driver_adapter_hdl
    amd_adapter_hdl_base <|-- amd_driver_adapter_hdl

    class amd_driver
    uvm_driver <|-- uvm_driver
    uvmf_driver_base <|-- amd_driver

    %% ----------------
    %% Sequence branch
    %% ----------------
    class uvm_transaction
    uvm_object <|-- uvm_transaction

    class uvm_sequence_item
    uvm_transaction <|-- uvm_sequence_item

    class uvm_reg_map
    uvm_transaction ..|> uvm_reg_map : friend

    class uvm_sequence_base
    uvm_sequence_item <|-- uvm_sequence_base

    class uvm_sequence
    uvm_sequence_base <|-- uvm_sequence

    %% -----------------
    %% UVMF
    %% -----------------
    class uvmf_transaction_base
    uvm_sequence_item <|-- uvmf_transaction_base

    class uvmf_virtual_sequence_base
    uvm_sequence <|-- uvmf_virtual_sequence_base

    %% -----------------
    %% AMD (VCN)
    %% -----------------
    class uvmf_sequence_base
    uvm_sequence <|-- uvmf_sequence_base

    class uvmf_sequencer_base
    uvm_sequencer <|-- uvmf_sequencer_base
```
