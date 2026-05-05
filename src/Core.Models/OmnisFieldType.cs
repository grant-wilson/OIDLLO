namespace OIDLLO.Core.Models;

/// <summary>
/// Omnis 7 window field types as they appear in the Omnis field type selector.
/// Maps directly from the schema $defs/FieldType enum.
/// </summary>
public enum OmnisFieldType
{
    Entry,
    Display,
    CheckBox,
    RadioButton,
    Pushbutton,
    ButtonArea,
    List,
    Picture,
    PopupMenu,
    DropdownList,
    PopupList,
    ComboBox,
    Table,
    ExternalArea,
    Unknown
}
