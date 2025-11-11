The Development Lifecycle in Omnis

Having introduced all the parts of Omnis, this section ties them into a whole by showing how the
development life cycle proceeds using Omnis.  After referring to different styles of product life cycle
(waterfall, spiral, and prototyping), this section shows how you can use the different parts of Omnis at
different stages of the life cycle (prototyping with windows and menus, coding with procedures, testing and
debugging with the debugger, and so on).

Having introduced all the parts of Omnis, this last section ties them into a whole by showing how the
development life cycle proceeds using Omnis.

The development life cycle is the process by which you develop the application.  There are as many different
styles of life cycle as there are development shops.  In current software engineering practice, there are three
major forms of life cycle:
q Waterfall
q Spiral
q Prototyping

The Waterfall model, formalized by Boehm, sees system development as a sequence of stages starting with
the system feasibility stage and ending with the operations and maintenance stage.  Development proceeds
by the successful completion of each stage leading to the start of the next stage (or the failure leading to
repetition of previous stages).

System
Feasibility

Plans and
Requirements

Product
Design

Detailed
Design

Code

Integration

Implementation

Operations
and
Maintenance

Goals for each stage include

q Feasibility

finding the right concept for the product

q Requirements

Specifying the required functions, interfaces, and performance

q Product Design

Overall architecture, control structure, and data structure for the product, including user manuals and
test plans

q Detailed Design

Detailed architecture and so on for each component

q Coding

Producing the software components

q Integration

Producing the complete product comprising the components

q Implementation

Producing the complete system on site

q Maintenance

Updating the system

The Spiral model, also
formalized by Boehm,
sees system development
as a spiraling,
incremental process that
emphasizes risk analysis
and iterative stages of
development.  It begins in
the center with
Requirements Analysis
and Prototype and moves
through the stages of
requirements, design, and
coding and testing.  The
key elements of the spiral
model are in the
evaluation phases of each
stage, which include risk
analysis and prototyping.
Each iteration of the
spiral goes through
objective determination,
evaluation, development,
and planning for the next

Risk Analysis

Risk Analysis

Commitment

Risk Analysis

Prototype

Prototype

Prototype

Prototype

Plan

Concept

Detailed
Design

Design

Code

Unit
Test

Integration

Acceptance
Test

Implementation

Plan

Integration

t
s
o
C
e
v

l

i
t
a
u
m
u
C

stage.

The Prototyping model emphasizes validation of the product through building prototypes.  This model is
informal with a process that is halfway between the Waterfall and Spiral models. You develop requirements
with quickly built prototypes, then implement the final product with a full design, code, and test process, but
without the lengthy risk analysis built into the spiral model.  The balance of opinion is that prototyping is
best during the Requirements and Product Design stage but after that the standard Waterfall should build a
"real" product instead of just finishing the prototype.  Prototyping later in the process leaves too little time
to build quality and performance into the final product.

Prototyping is well suited to work with a client/server development environment such as Omnis because it
permits rapid development of user interfaces and database connections without the long coding cycle
required for applications built with standard programming languages.  Using more or less formality
determines the structure of the overall process; Omnis accommodates all levels of process formality.

To read more about development life cycles, see the following references:
q Barry W. Boehm, Software Engineering Economics, Prentice-Hall, 1981.
q Barry W. Boehm,  A spiral model of software development and enhancement.  Computer, May 1988.
q David King, Project Management Made Simple, Yourdon Press, 1992.
q Roger S. Pressman, Software Engineering:  A Practitioner's Approach, McGraw-Hill, 1987.

