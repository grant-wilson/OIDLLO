# The Development Lifecycle in Omnis

Having introduced all the parts of Omnis, this section ties them into a whole by showing how the development life cycle proceeds using Omnis. After referring to different styles of product life cycle (waterfall, spiral, and prototyping), this section shows how you can use the different parts of Omnis at different stages of the life cycle (prototyping with windows and menus, coding with procedures, testing and debugging with the debugger, and so on).

## Overview

The development life cycle is the process by which you develop the application. There are as many different styles of life cycle as there are development shops. In current software engineering practice, there are three major forms of life cycle:

- Waterfall
- Spiral
- Prototyping

## The Waterfall Model

The Waterfall model, formalized by Boehm, sees system development as a sequence of stages starting with the system feasibility stage and ending with the operations and maintenance stage. Development proceeds by the successful completion of each stage leading to the start of the next stage (or the failure leading to repetition of previous stages).

**Development Stages:**

System Feasibility → Plans and Requirements → Product Design → Detailed Design → Code → Integration → Implementation → Operations and Maintenance

### Goals for Each Stage

- **Feasibility**: Finding the right concept for the product

- **Requirements**: Specifying the required functions, interfaces, and performance

- **Product Design**: Overall architecture, control structure, and data structure for the product, including user manuals and test plans

- **Detailed Design**: Detailed architecture and so on for each component

- **Coding**: Producing the software components

- **Integration**: Producing the complete product comprising the components

- **Implementation**: Producing the complete system on site

- **Maintenance**: Updating the system

## The Spiral Model

The Spiral model, also formalized by Boehm, sees system development as a spiraling, incremental process that emphasizes risk analysis and iterative stages of development. It begins in the center with Requirements Analysis and Prototype and moves through the stages of requirements, design, and coding and testing.

The key elements of the spiral model are in the evaluation phases of each stage, which include risk analysis and prototyping. Each iteration of the spiral goes through objective determination, evaluation, development, and planning for the next stage.

**Key Components:**

- Risk Analysis (multiple iterations)
- Prototyping (multiple iterations)
- Concept → Plan → Design → Detailed Design → Code → Unit Test → Integration → Acceptance Test → Implementation
- Cumulative Cost evaluation
- Commitment phases

## The Prototyping Model

The Prototyping model emphasizes validation of the product through building prototypes. This model is informal with a process that is halfway between the Waterfall and Spiral models. You develop requirements with quickly built prototypes, then implement the final product with a full design, code, and test process, but without the lengthy risk analysis built into the spiral model.

The balance of opinion is that prototyping is best during the Requirements and Product Design stage but after that the standard Waterfall should build a "real" product instead of just finishing the prototype. Prototyping later in the process leaves too little time to build quality and performance into the final product.

## Prototyping with Omnis

Prototyping is well suited to work with a client/server development environment such as Omnis because it permits rapid development of user interfaces and database connections without the long coding cycle required for applications built with standard programming languages. Using more or less formality determines the structure of the overall process; Omnis accommodates all levels of process formality.

## Further Reading

To read more about development life cycles, see the following references:

- Barry W. Boehm, *Software Engineering Economics*, Prentice-Hall, 1981.
- Barry W. Boehm, "A spiral model of software development and enhancement." *Computer*, May 1988.
- David King, *Project Management Made Simple*, Yourdon Press, 1992.
- Roger S. Pressman, *Software Engineering: A Practitioner's Approach*, McGraw-Hill, 1987.