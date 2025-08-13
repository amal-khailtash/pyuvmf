    note for uvm_void "UVM Class Hierarchy"
    note "From Duck till Zebra"
    uvm_void : +int age
    uvm_void : +String gender
    uvm_void : +isMammal()
    uvm_void : +mate()
        +String beakColor
        +swim()
        +quack()
        -int sizeInFeet
        -canEat()
        +bool is_wild
        +run()

    note for uvm_component "Component branch"
    note for uvm_sequence_item "Sequence branch"
    ..direction RL
    namespace BaseShapes {
    }

    classA --|> classB : Inheritance
    classC --* classD : Composition
    classE --o classF : Aggregation
    classG --> classH : Association
    classI -- classJ : Link(Solid)
    classK ..> classL : Dependency
    classM ..|> classN : Realization
    classO .. classP : Link(Dashed)

<style>
  .styleClass > rect {
    fill: #ff0000;
    stroke: #ffff00;
    stroke-width: 4px;
  }
</style>
