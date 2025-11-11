# Drop Attributes of Window Objects

You can drop data onto a field only if you set the field's drop attribute (`$drop`). The following constants define which types of fields can be dropped onto a target field:

| Constant | Description |
|----------|-------------|
| `kNoDrop` | Stop field being dropped on |
| `kDropEdit` | Allow dropping of edit fields |
| `kDropButton` | Allow dropping of buttons |
| `kDropStdList` | Allow dropping of standard lists |
| `kDropPicture` | Allow dropping of pictures |
| `kDropDroplists` | Allow dropping of dropdown lists |
| `kDropPopMenu` | Allow dropping of popup menus |
| `kDropComboBox` | Allow dropping of combo boxes |
| `kDropTable` | Allow dropping of table fields |
| `kDropAll` | Allow dropping of all field types |