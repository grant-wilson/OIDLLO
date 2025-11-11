Multiple-Library Projects

Multiple Libraries

Programming languages have a strong regressive tendency.  Each generation of programming language
reproduces the stages of development of the previous ones.  It usually takes several redesigns of a language
to get to the stage of providing modular pieces that can work well in tandem.  As we learn more about how
to abstract the programming of computers, we learn how to design better languages; but in fact we tend to
make the same mistakes.  Omnis is no exception to the general trend of fourth-generation languages in that
it went through several versions without providing a modular design capability.  But the current version,
Omnis 7, does provide modularity:  the library.  Instead of forcing you to include all your application objects
in a single file, Omnis now lets you break it up into separate libraries that you can load together or
separately.

You can read the software engineering literature for all the advantages of modular design; that’s not the
purpose of this manual.  But you can easily see some of the basic advantages:
q You can break apart the work into smaller, less complex subsystems
q You can develop the subsystems in different programming groups
q You can test the subsystems separately
q You can reuse libraries in different applications, mixing and matching reusable code without

modification

