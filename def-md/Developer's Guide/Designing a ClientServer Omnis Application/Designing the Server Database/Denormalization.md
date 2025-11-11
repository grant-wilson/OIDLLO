To get rid of this violation, break out the address and the agent name into a separate Agents table, creating
an agent ID and making it the primary key.

ID
1
4
8

ID
1

Name
Samaki Beach
Smugglers Bay
Siafu Safaris

Country
Kenya
Jamaica
Tanzania

Ag_ID
1
1
1

Name
World-Wide Tours

Addr1
Safari House

City
London

Ideally, this will leave you with only simple value constraints between columns in a single row, which you
can easily enforce using CHECK constraints in SQL (see Client/Server Programming) or with simple
validation procedures in your application.  The structure of tables and keys now represents the complete set
of objects and relationships you are trying to model.  But you're not finished yet, necessarily.
Denormalization
After you work with your database and client applications for awhile, you will get a feel for how well your
clients perform and where the performance trouble spots are.  You may find that certain SQL joins take up a
lot of time, or that nested selects referring to several tables for looking up values are quite slow.

