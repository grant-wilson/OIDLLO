# Database Performance Optimization

One way to speed these things up is to undo the careful design you've just finished. To speed up performance, you can "pre-join" tables by denormalizing the database, combining tables into single tables with redundant data instead of relying on joins to gather the data together. 

For example, if you find yourself with an unchanging set of agents but a constantly changing and very large set of tours, you might combine the agent information with the tour information into a single Tours table. This version of the Tours table represents the fact that an agent might have multiple tours by duplicating the agent data. The result: you're back to where you were in the last section, with a single table having duplicate names and addresses. If you index the agent columns, you can quickly get agent information, but you no longer have to join the Agents and Tours table when you want to include agent information with tour information, improving performance in those cases.

> **Note:** Of course, you are making an explicit tradeoff here between performance and design. You are introducing redundancy and constraints that your client application will have to maintain, so you will need to code the additional procedures to do that, either as application procedures or as database procedures.

# Computer-Aided Design

There are many Computer-Aided Software Engineering (CASE) tools on the market for most operating systems that let you use graphical techniques to design your database schema (and the rest of your application as well). With a sufficiently large database, you will find that using a CASE tool significantly enhances your ability to communicate your design as well as enhancing your productivity in producing the design.

## SILVERRUN CASE Bridge

Omnis provides a CASE bridge to SILVERRUN, a CASE tool from Computer Systems Advisors. You can build your data model in SILVERRUN, then export it and import it into Omnis file format objects, or you can build file formats and export them to SILVERRUN models. See *The CASE Bridge in Database Administration* for details on using the CASE bridge.

### Importing from SILVERRUN to Omnis

To take a SILVERRUN model into Omnis:

1. Create a physical data model in SILVERRUN RDM
2. Export it using the SILVERRUN export facility using the export parameters files
3. Open the destination libraries in the Format Browser and open the CASE bridge library
4. Click the CASE Bridge import pushbutton and specify which libraries should receive which file formats
5. Push a pushbutton to begin the import

### Exporting from Omnis to SILVERRUN

To export file formats into a SILVERRUN model:

1. Open the CASE Bridge and open all source libraries in the Omnis format browser
2. Click the CASE bridge export pushbutton and select which file formats in which libraries to export
3. Click a pushbutton to generate a SILVERRUN import file
4. Import the data into SILVERRUN, using the import parameters file