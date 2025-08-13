```mermaid

---
title: UVMF Class Hierarchy
---

classDiagram

    %%-----------------
    %% Sequence branch
    %%----------------
    class uvm_sequence_item

    class uvm_sequence {
    +body()
    }


    %%------------------
    %% UVMF
    %% -----------------
    class uvmf_transaction_base
    uvm_sequence_item <|-- uvmf_transaction_base

    class uvmf_virtual_sequence_base
    uvm_sequence <|-- uvmf_virtual_sequence_base

    class uvmf_sequence_base
    uvm_sequence <|-- uvmf_sequence_base


    %% -----------------
    %% AMD (VCN)
    %% -----------------
    class amd_transaction
    uvmf_transaction_base <|-- amd_transaction


    class amd_sequence
    uvmf_sequence_base <|-- amd_sequence

    class amd_virtual_sequence
    uvmf_virtual_sequence_base <|-- amd_virtual_sequence






    class uvm_object
    class uvm_sequencer
    class uvm_driver
    class uvm_monitor
    class uvm_agent
    class uvm_subscriber
    class uvm_scoreboard
    class uvm_env
    class uvm_test


    %%------------------
    %% UVMF
    %% -----------------

    class uvmf_sequencer_base
    uvm_sequencer <|-- uvmf_sequencer_base


    class uvmf_virtual_sequencer_base
    uvm_sequencer <|--  uvmf_virtual_sequencer_base



    class uvmf_driver_base
    uvm_driver <|-- uvmf_driver_base

    class uvmf_driver_proxy_base
    uvm_driver <|-- uvmf_driver_proxy_base



    class uvmf_monitor_base
    uvm_monitor <|-- uvmf_monitor_base

    class uvmf_monitor_proxy_base
    uvm_monitor <|-- uvmf_monitor_proxy_base



    class uvmf_parameterized_agent
    uvm_agent <|-- uvmf_parameterized_agent

    class uvmf_parameterized_agent_configuration_base
    uvm_object <|-- uvmf_parameterized_agent_configuration_base



    class uvmf_predictor_base
    uvm_subscriber <|-- uvmf_predictor_base

    class uvmf_sorting_predictor_base
    uvm_subscriber <|-- uvmf_sorting_predictor_base



    class uvmf_scoreboard_base
    uvm_scoreboard <|-- uvmf_scoreboard_base

    class uvmf_in_order_race_scoreboard
    uvmf_scoreboard_base <|-- uvmf_in_order_race_scoreboard

    class uvmf_in_order_race_scoreboard_array
    uvmf_scoreboard_base <|-- uvmf_in_order_race_scoreboard_array

    class uvmf_in_order_scoreboard
    uvmf_scoreboard_base <|-- uvmf_in_order_scoreboard

    class uvmf_in_order_scoreboard_array
    uvmf_scoreboard_base <|-- uvmf_in_order_scoreboard_array

    class uvmf_out_of_order_race_scoreboard
    uvmf_scoreboard_base <|-- uvmf_out_of_order_race_scoreboard

    class uvmf_out_of_order_scoreboard
    uvmf_scoreboard_base <|-- uvmf_out_of_order_scoreboard



    class uvmf_environment_base
    uvm_env <|-- uvmf_environment_base

    class uvmf_environment_configuration_base
    uvm_object <|-- uvmf_environment_configuration_base



    class uvmf_test_base
    uvm_test <|-- uvmf_test_base


    %% -----------------
    %% AMD (VCN)
    %% -----------------


    class amd_transaction_cvr
    uvm_subscriber <|-- amd_transaction_cvr


    class amd_sequencer
    uvmf_sequencer_base <|-- amd_sequencer

    class amd_virtual_sequencer
    uvmf_virtual_sequencer_base <|-- amd_virtual_sequencer


    class amd_adapter_base
    uvm_component <|-- amd_adapter_base

    class amd_adapter_hdl_base
    uvm_component <|-- amd_adapter_hdl_base

    class amd_adapter_hdl
    amd_adapter_hdl_base <|-- amd_adapter_hdl

    class amd_driver
    uvmf_driver_base <|-- amd_driver

    class amd_driver_adapter
    amd_adapter_base <|-- amd_driver_adapter

    class amd_driver_adapter_hdl
    amd_adapter_hdl_base <|-- amd_driver_adapter_hdl


    class amd_monitor
    uvmf_monitor_base <|-- amd_monitor

    class amd_monitor_adapter
    amd_adapter_base <|-- amd_monitor_adapter

    class amd_monitor_adapter_hdl
    amd_adapter_hdl_base <|-- amd_monitor_adapter_hdl


    class amd_agent
    uvmf_parameterized_agent <|-- amd_agent

    class amd_agent_configuration
    uvmf_parameterized_agent_configuration_base <|-- amd_agent_configuration


    class amd_predictor
    uvmf_predictor_base <|-- amd_predictor

    class amd_sorting_predictor
    uvmf_sorting_predictor_base <|-- amd_sorting_predictor



    class amd_scoreboard
    uvmf_scoreboard_base <|-- amd_scoreboard

    class amd_in_order_race_scoreboard_array
    uvmf_in_order_race_scoreboard_array <|-- amd_in_order_race_scoreboard_array

    class amd_in_order_race_scoreboard
    uvmf_in_order_race_scoreboard <|-- amd_in_order_race_scoreboard

    class amd_in_order_scoreboard_array
    uvmf_in_order_scoreboard_array <|-- amd_in_order_scoreboard_array

    class amd_in_order_scoreboard
    uvmf_in_order_scoreboard <|-- amd_in_order_scoreboard

    class amd_out_of_order_race_scoreboard
    uvmf_out_of_order_race_scoreboard <|-- amd_out_of_order_race_scoreboard

    class amd_out_of_order_scoreboard
    uvmf_out_of_order_scoreboard <|-- amd_out_of_order_scoreboard



    class amd_env
    uvmf_environment_base  <|-- amd_env

    class amd_env_configuration
    uvmf_environment_configuration_base <|-- amd_env_configuration


    class amd_test
    uvmf_test_base <|-- amd_test
```