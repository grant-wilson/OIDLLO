Report Section
Detail

A report section
detail is an object
that defines a
report section.
See Developing
Reports for more
information about
report sections.
Two kinds of
sections, the page
footer and the
end-of-report
sections, don’t
have any
attributes at all
and hence do not
appear in the
attribute tree.

Report Section Detail

$sectiontype
$startmode

$startspacing

Header Section Detail

Body Section Detail

$pagemode

$pagespacing

Subtotal Section Detail

Record Section Detail

$userecspacing

Report section details come in several varieties that differ in specific option settings that apply to all, some,
or none of the section types.  All section details  have

q a section type that gives the specific kind of section involved ($sectiontype)
q a specification of where the section starts relative to the previous section or the page margin

($startmode) and how far ($startspacing) in inches or centimeters.

The report section may be a header section (report heading or page header) with no additional attributes, or
it may be a body section (a subtotal, total, or record section).  All body sections have page-related options
specifying the page break behavior ($pagemode) and how much space left on the bottom of a page will
cause a page break ($pagespacing).

Subtotal and total sections have no further attributes.  Record sections have one additional attribute
corresponding to the Use record spacing after record section ($userecspacing).

