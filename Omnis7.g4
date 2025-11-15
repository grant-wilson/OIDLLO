/**
 * ANTLR4 Grammar for Omnis 7 Programming Language
 * 
 * This grammar defines the syntax for the Omnis 7 programming language,
 * a Pascal-like interpreted language used in Omnis Studio for building
 * client/server applications.
 * 
 * Key Language Features:
 * - Pascal-like syntax
 * - Over 450 built-in commands
 * - Constructs: If-End If, While-End While, For-End For, Repeat-Until, Switch-End Switch
 * - Local and format variables
 * - Parameter passing and return values
 * - Hash variables (global scope with # prefix)
 * - Rich set of functions for strings, dates, numbers, lists
 * - SQL integration
 */

grammar Omnis7;

// ============================================================================
// PARSER RULES
// ============================================================================

// A program is a sequence of statements
program
    : statement* EOF
    ;

// Statement can be a command, control structure, or comment
statement
    : command
    | controlStructure
    | variableDeclaration
    | comment
    | SEMI? // empty statement
    ;

// Comments start with semicolon
comment
    : SEMI .*? (NEWLINE | EOF)
    ;

// ============================================================================
// VARIABLE DECLARATIONS
// ============================================================================

variableDeclaration
    : localVariable
    | formatVariable
    | libraryVariable
    | parameter
    ;

localVariable
    : LOCAL_VARIABLE variableName fieldType (EQUALS initialValue)?
    ;

formatVariable
    : FORMAT_VARIABLE variableName fieldType (EQUALS initialValue)?
    ;

libraryVariable
    : LIBRARY_VARIABLE variableName fieldType (EQUALS initialValue)?
    ;

parameter
    : PARAMETER variableName fieldType
    ;

fieldType
    : CHARACTER (NUMBER)?           // Character with optional max length
    | INTEGER                       // Integer
    | LONG_INTEGER                  // Long integer
    | SHORT_INTEGER                 // Short integer
    | NUMBER numberPrecision?       // Number with optional decimal places
    | DATE dateSubtype?             // Date with optional subtype
    | BOOLEAN                       // Boolean
    | LIST                          // List
    | PICTURE                       // Picture
    | BINARY                        // Binary
    | ITEMREF                       // Item reference
    | FIELDNAME                     // Field name reference
    ;

numberPrecision
    : NUMBER K_DP                   // e.g., "0 dp", "2 dp", "14 dp"
    ;

dateSubtype
    : DATE_1900
    | DATE_1980
    | DATE_2000
    | TIME
    | DATETIME
    ;

variableName
    : IDENTIFIER
    | HASH_VAR                      // Hash variables like #1, #S1, #L1
    | PERCENT_VAR                   // Local % variables like %count
    | DOUBLE_PERCENT_VAR            // Local %% variables like %%name
    ;

initialValue
    : expression
    ;

// ============================================================================
// CONTROL STRUCTURES
// ============================================================================

controlStructure
    : ifStatement
    | whileStatement
    | repeatStatement
    | forStatement
    | switchStatement
    | reversibleBlock
    ;

// If-End If construct
ifStatement
    : ifClause elseIfClause* elseClause? END_IF
    ;

ifClause
    : IF_CALCULATION expression
    | IF_FLAG_TRUE
    | IF_FLAG_FALSE
    | IF_CANCELED
    ;

elseIfClause
    : ELSE_IF_CALCULATION expression
    | ELSE_IF_FLAG_TRUE
    | ELSE_IF_FLAG_FALSE
    | statement*
    ;

elseClause
    : ELSE statement*
    ;

// While-End While construct
whileStatement
    : whileClause statement* END_WHILE
    ;

whileClause
    : WHILE_CALCULATION expression
    | WHILE_FLAG_TRUE
    | WHILE_FLAG_FALSE
    ;

// Repeat-Until construct
repeatStatement
    : REPEAT statement* untilClause
    ;

untilClause
    : UNTIL_CALCULATION expression
    | UNTIL_FLAG_TRUE
    | UNTIL_FLAG_FALSE
    | UNTIL_BREAK
    ;

// For-End For construct
forStatement
    : forClause statement* END_FOR
    ;

forClause
    : FOR_EACH_LINE_IN_LIST forOptions? FROM expression TO expression (STEP expression)?
    | FOR_FIELD_VALUE variableName (EQUALS expression)? TO expression (STEP expression)?
    ;

forOptions
    : LPAREN (SELECTED_LINES_ONLY)? (COMMA? DESCENDING)? RPAREN
    ;

// Switch-End Switch construct
switchStatement
    : SWITCH statement* caseClause+ defaultClause? END_SWITCH
    ;

caseClause
    : CASE expression statement*
    ;

defaultClause
    : DEFAULT statement*
    ;

// Reversible block
reversibleBlock
    : BEGIN_REVERSIBLE_BLOCK statement* END_REVERSIBLE_BLOCK
    ;

// ============================================================================
// COMMANDS
// ============================================================================

command
    : calculationCommand
    | dataCommand
    | flowControlCommand
    | procedureCommand
    | windowCommand
    | fileCommand
    | listCommand
    | sqlCommand
    | messageCommand
    | systemCommand
    | externalCommand
    | testCommand
    | setCommand
    | otherCommand
    ;

// Calculate command
calculationCommand
    : CALCULATE variableName AS expression commandOptions?
    | SET_REFERENCE expression
    ;

commandOptions
    : LPAREN optionList? RPAREN
    ;

optionList
    : commandOption (COMMA commandOption)*
    ;

commandOption
    : USE_FLD_OF_NAME
    | REDRAW_FIELD
    | ALL_WINDOWS
    | IDENTIFIER
    ;

// Data manipulation commands
dataCommand
    : CLEAR_DATA
    | ENTER_DATA
    | FIND (FIRST | LAST)?
    | NEXT
    | PREVIOUS
    | DELETE (WITH_CONFIRMATION)?
    | PREPARE_FOR_EDIT
    | PREPARE_FOR_INSERT (WITH_CURRENT_VALUES)?
    | UPDATE_FILES (IF_FLAG_SET)?
    | FLUSH_DATA (NOW)?
    | LOAD_FROM_LIST
    | BUILD_LIST_FROM_FILE
    | BUILD_LIST_FROM_SELECT_TABLE
    ;

// Flow control commands
flowControlCommand
    : BREAK_TO_END_OF_LOOP
    | BREAK_TO_END_OF_SWITCH
    | JUMP_TO_START_OF_LOOP
    | QUIT_PROCEDURE (quitOption)?
    | QUIT_ALL_PROCEDURES
    | QUIT_TO_ENTER_DATA
    | QUIT_OMNIS
    ;

quitOption
    : LPAREN (FLAG_CLEAR | FLAG_SET) RPAREN
    ;

// Procedure commands
procedureCommand
    : CALL_PROCEDURE procedureRef (procedureParams)?
    | CALL_PROCEDURE_WITH_RETURN_VALUE procedureRef (procedureParams)? WITH_RETURN_VALUE variableName
    | CALL_EXTERNAL_ROUTINE IDENTIFIER (procedureParams)?
    | CALL_EXTERNAL_WITH_RETURN_VALUE IDENTIFIER (procedureParams)? WITH_RETURN_VALUE variableName
    ;

procedureRef
    : IDENTIFIER SLASH NUMBER                    // Format/ProcedureNumber
    | IDENTIFIER                                  // Just procedure name
    ;

procedureParams
    : LPAREN expressionList? RPAREN
    ;

// Window commands
windowCommand
    : OPEN_WINDOW windowRef windowOpenOptions?
    | CLOSE_WINDOW (windowRef)?
    | CLOSE_ALL_WINDOWS
    | CLOSE_TOP_WINDOW
    | REDRAW_WINDOWS
    | REDRAW_NAMED_FIELDS fieldList
    | REDRAW_NUMBERED_FIELDS fieldList
    | ENABLE_FIELDS fieldList
    | DISABLE_FIELDS fieldList
    | SHOW_FIELDS fieldList
    | HIDE_FIELDS fieldList
    ;

windowRef
    : IDENTIFIER
    ;

windowOpenOptions
    : LPAREN (MAXIMIZED | MINIMIZED)? RPAREN
    ;

fieldList
    : LPAREN variableName (COMMA variableName)* RPAREN
    | variableName
    ;

// File commands
fileCommand
    : OPEN_DATA_FILE IDENTIFIER
    | CLOSE_DATA_FILE IDENTIFIER?
    | SET_CURRENT_DATA_FILE IDENTIFIER
    | SET_MAIN_FILE IDENTIFIER
    | CLEAR_MAIN_FILE
    | CLEAR_ALL_FILES
    | CREATE_DATA_FILE IDENTIFIER
    ;

// List commands
listCommand
    : SET_CURRENT_LIST variableName
    | DEFINE_LIST listColumnDefinition
    | ADD_LINE_TO_LIST
    | INSERT_LINE_IN_LIST
    | DELETE_LINE_IN_LIST
    | REPLACE_LINE_IN_LIST
    | CLEAR_LIST
    | CLEAR_LINE_IN_LIST
    | SELECT_LIST_LINES lineRange?
    | DESELECT_LIST_LINES lineRange?
    | SORT_LIST sortOptions?
    | SEARCH_LIST
    | MERGE_LIST
    ;

listColumnDefinition
    : LBRACE variableName (COMMA variableName)* RBRACE
    ;

lineRange
    : LPAREN expression (TO expression)? RPAREN
    ;

sortOptions
    : LPAREN sortOption (COMMA sortOption)* RPAREN
    ;

sortOption
    : IDENTIFIER
    | NUMBER
    ;

// SQL commands
sqlCommand
    : START_SESSION sessionType
    | SET_CURRENT_SESSION IDENTIFIER
    | COMMIT_CURRENT_SESSION
    | ROLLBACK_CURRENT_SESSION
    | SET_DATABASE_VERSION IDENTIFIER
    | SET_HOSTNAME expression
    | SET_USERNAME expression
    | SET_PASSWORD expression
    | PERFORM_SQL sqlExpression
    | BEGIN_SQL_SCRIPT
    | END_SQL_SCRIPT
    | EXECUTE_SQL_SCRIPT
    | DECLARE_CURSOR IDENTIFIER
    | OPEN_CURSOR IDENTIFIER?
    | CLOSE_CURSOR IDENTIFIER?
    | FETCH_FIRST_ROW
    | FETCH_NEXT_ROW
    | FETCH_LAST_ROW
    | FETCH_PREVIOUS_ROW
    | FETCH_CURRENT_ROW
    ;

sessionType
    : LBRACE IDENTIFIER RBRACE
    ;

sqlExpression
    : LBRACE sqlStatement RBRACE
    ;

sqlStatement
    : .*?  // SQL statements can contain arbitrary SQL
    ;

// Message commands
messageCommand
    : OK_MESSAGE messageText
    | YES_NO_MESSAGE messageText
    | NO_YES_MESSAGE messageText
    | WORKING_MESSAGE messageText
    | CLOSE_WORKING_MESSAGE
    | MESSAGE_TIMEOUT expression
    | SOUND_BELL
    ;

messageText
    : LBRACE expression RBRACE
    | expression
    ;

// System commands
systemCommand
    : OPEN_LIBRARY IDENTIFIER
    | CLOSE_LIBRARY IDENTIFIER?
    | SET_DESIGN_LIBRARY IDENTIFIER
    | LAUNCH_PROGRAM expression (programStartMode)?
    | QUIT_ALL_IF_CANCELED
    | TRACE_ON
    | TRACE_OFF
    | BREAKPOINT
    ;

programStartMode
    : LPAREN (START_NORMAL | START_MINIMIZED | START_MAXIMIZED) RPAREN
    ;

// External commands
externalCommand
    : CALL_DLL expression (procedureParams)?
    | REGISTER_DLL expression
    | LOAD_EXTERNAL_ROUTINE expression
    | UNLOAD_EXTERNAL_ROUTINE expression
    ;

// Test commands
testCommand
    : TEST_FOR_VALID_CALCULATION testExpression
    | TEST_FOR_CURRENT_RECORD
    | TEST_FOR_UNIQUE_INDEX_VALUE
    | TEST_FOR_WINDOW_OPEN windowRef
    | TEST_FOR_MENU_INSTALLED IDENTIFIER
    | TEST_FOR_FIELD_ENABLED variableName
    | TEST_FOR_FIELD_VISIBLE variableName
    | TEST_FOR_ONLY_ONE_USER
    | TEST_IF_FILE_EXISTS expression
    | TEST_IF_LIST_LINE_SELECTED
    | TEST_CLIPBOARD
    ;

testExpression
    : LBRACE expression RBRACE
    ;

// Set commands
setCommand
    : SET_RETURN_VALUE expression
    | SET_EVENT_RECIPIENT expression
    | SET_WINDOW_CONTROL_PROCEDURE procedureRef
    | SET_LIBRARY_CONTROL_PROCEDURE procedureRef
    | SET_TIMER_PROCEDURE procedureRef (COMMA expression)?
    | CLEAR_WINDOW_CONTROL_PROCEDURE
    | CLEAR_LIBRARY_CONTROL_PROCEDURE
    | CLEAR_TIMER_PROCEDURE
    ;

// Other common commands
otherCommand
    : IDENTIFIER (expression | commandOptions)*     // Generic command with parameters
    ;

// ============================================================================
// EXPRESSIONS
// ============================================================================

expression
    : primary                                                           # primaryExpression
    | expression op=(MULTIPLY | DIVIDE | MOD) expression               # multiplicativeExpression
    | expression op=(PLUS | MINUS) expression                          # additiveExpression
    | expression op=(LT | LE | GT | GE | EQ | NE) expression          # relationalExpression
    | expression op=(AND | OR | AMPERSAND | PIPE) expression           # logicalExpression
    | NOT expression                                                    # notExpression
    | MINUS expression                                                  # unaryMinusExpression
    | functionCall                                                      # functionExpression
    | LPAREN expression RPAREN                                          # parenExpression
    ;

primary
    : literal
    | variableName
    | HASH_VAR
    | PERCENT_VAR
    | DOUBLE_PERCENT_VAR
    ;

literal
    : NUMBER
    | STRING
    | TRUE
    | FALSE
    | K_NULL
    | HASH_NULL
    ;

// ============================================================================
// FUNCTIONS
// ============================================================================

functionCall
    : stringFunction
    | numericFunction
    | dateFunction
    | listFunction
    | systemFunction
    | calculationFunction
    | fieldFunction
    | lookupFunction
    ;

// String functions
stringFunction
    : ASC_FUNC LPAREN expression COMMA expression RPAREN
    | CAP_FUNC LPAREN expression RPAREN
    | CHK_FUNC LPAREN expression COMMA expression COMMA expression RPAREN
    | CHR_FUNC LPAREN expressionList RPAREN
    | CON_FUNC LPAREN expressionList RPAREN
    | LEN_FUNC LPAREN expression RPAREN
    | LOW_FUNC LPAREN expression RPAREN
    | MID_FUNC LPAREN expression COMMA expression (COMMA expression)? RPAREN
    | POS_FUNC LPAREN expression COMMA expression RPAREN
    | UPP_FUNC LPAREN expression RPAREN
    ;

// Numeric functions
numericFunction
    : ABS_FUNC LPAREN expression RPAREN
    | INT_FUNC LPAREN expression RPAREN
    | RND_FUNC LPAREN expression (COMMA expression)? RPAREN
    | SQR_FUNC LPAREN expression RPAREN
    | SQRT_FUNC LPAREN expression RPAREN
    | MOD_FUNC LPAREN expression COMMA expression RPAREN
    | MAX_FUNC LPAREN expressionList RPAREN
    | MIN_FUNC LPAREN expressionList RPAREN
    | SIN_FUNC LPAREN expression RPAREN
    | COS_FUNC LPAREN expression RPAREN
    | TAN_FUNC LPAREN expression RPAREN
    | LOG_FUNC LPAREN expression RPAREN
    | EXP_FUNC LPAREN expression RPAREN
    ;

// Date functions
dateFunction
    : YEAR_FUNC LPAREN expression RPAREN
    | MONTH_FUNC LPAREN expression RPAREN
    | DAY_FUNC LPAREN expression RPAREN
    | HOUR_FUNC LPAREN expression RPAREN
    | MINUTE_FUNC LPAREN expression RPAREN
    | SECOND_FUNC LPAREN expression RPAREN
    | DAT_FUNC LPAREN expression RPAREN
    | TIM_FUNC LPAREN expression RPAREN
    ;

// List functions
listFunction
    : LST_FUNC LPAREN expressionList RPAREN
    | JST_FUNC LPAREN expression (COMMA expression)* RPAREN
    ;

// System functions
systemFunction
    : FLD_FUNC LPAREN expressionList RPAREN
    | EVAL_FUNC LPAREN expression RPAREN
    | EVALF_FUNC LPAREN expression RPAREN
    ;

// Calculation functions
calculationFunction
    : EVAL_FUNC LPAREN expression RPAREN
    | EVALF_FUNC LPAREN expression RPAREN
    ;

// Field functions
fieldFunction
    : FLD_FUNC LPAREN expressionList RPAREN
    ;

// Lookup functions
lookupFunction
    : LKP_FUNC LPAREN expressionList RPAREN
    ;

expressionList
    : expression (COMMA expression)*
    ;

// ============================================================================
// LEXER RULES
// ============================================================================

// Keywords - Variable declarations
LOCAL_VARIABLE      : 'Local variable' | 'Local Variable';
FORMAT_VARIABLE     : 'Format variable' | 'Format Variable';
LIBRARY_VARIABLE    : 'Library variable' | 'Library Variable';
PARAMETER           : 'Parameter';

// Keywords - Data types
CHARACTER           : 'Character' | 'Char';
INTEGER             : 'Integer';
LONG_INTEGER        : 'Long integer' | 'Long Integer';
SHORT_INTEGER       : 'Short integer' | 'Short Integer';
NUMBER              : [0-9]+ | 'Number';
DATE                : 'Date';
BOOLEAN             : 'Boolean';
LIST                : 'List';
PICTURE             : 'Picture';
BINARY              : 'Binary';
ITEMREF             : 'Item reference' | 'Itemref';
FIELDNAME           : 'Field name' | 'Fieldname';

// Date subtypes
DATE_1900           : 'Date 1900';
DATE_1980           : 'Date 1980';
DATE_2000           : 'Date 2000';
TIME                : 'Time';
DATETIME            : 'Datetime';
K_DP                : 'dp' | 'DP';

// Keywords - Control structures
IF_CALCULATION      : 'If calculation' | 'If';
IF_FLAG_TRUE        : 'If flag true';
IF_FLAG_FALSE       : 'If flag false';
IF_CANCELED         : 'If canceled' | 'If cancelled';
ELSE_IF_CALCULATION : 'Else If calculation' | 'Else If';
ELSE_IF_FLAG_TRUE   : 'Else If flag true';
ELSE_IF_FLAG_FALSE  : 'Else If flag false';
ELSE                : 'Else';
END_IF              : 'End If';

WHILE_CALCULATION   : 'While calculation' | 'While';
WHILE_FLAG_TRUE     : 'While flag true';
WHILE_FLAG_FALSE    : 'While flag false';
END_WHILE           : 'End While';

REPEAT              : 'Repeat';
UNTIL_CALCULATION   : 'Until calculation' | 'Until';
UNTIL_FLAG_TRUE     : 'Until flag true';
UNTIL_FLAG_FALSE    : 'Until flag false';
UNTIL_BREAK         : 'Until break';

FOR_EACH_LINE_IN_LIST : 'For each line in list' | 'For';
FOR_FIELD_VALUE     : 'For field value';
END_FOR             : 'End For';
FROM                : 'from';
TO                  : 'to';
STEP                : 'step';
SELECTED_LINES_ONLY : 'Selected lines only';
DESCENDING          : 'Descending';

SWITCH              : 'Switch';
CASE                : 'Case';
DEFAULT             : 'Default';
END_SWITCH          : 'End Switch';

BEGIN_REVERSIBLE_BLOCK : 'Begin reversible block';
END_REVERSIBLE_BLOCK   : 'End reversible block';

// Keywords - Commands
CALCULATE           : 'Calculate';
AS                  : 'as';
SET_REFERENCE       : 'Set reference';

CLEAR_DATA          : 'Clear data';
ENTER_DATA          : 'Enter data';
FIND                : 'Find';
FIRST               : 'first';
LAST                : 'last';
NEXT                : 'Next';
PREVIOUS            : 'Previous';
DELETE              : 'Delete';
WITH_CONFIRMATION   : 'with confirmation';
PREPARE_FOR_EDIT    : 'Prepare for edit';
PREPARE_FOR_INSERT  : 'Prepare for insert';
WITH_CURRENT_VALUES : 'with current values';
UPDATE_FILES        : 'Update files';
IF_FLAG_SET         : 'if flag set';
FLUSH_DATA          : 'Flush data';
NOW                 : 'now';
LOAD_FROM_LIST      : 'Load from list';
BUILD_LIST_FROM_FILE : 'Build list from file';
BUILD_LIST_FROM_SELECT_TABLE : 'Build list from select table';

BREAK_TO_END_OF_LOOP   : 'Break to end of loop';
BREAK_TO_END_OF_SWITCH : 'Break to end of switch';
JUMP_TO_START_OF_LOOP  : 'Jump to start of loop';
QUIT_PROCEDURE      : 'Quit procedure';
QUIT_ALL_PROCEDURES : 'Quit all procedures';
QUIT_TO_ENTER_DATA  : 'Quit to enter data';
QUIT_OMNIS          : 'Quit Omnis';
FLAG_CLEAR          : 'flag clear';
FLAG_SET            : 'flag set';

CALL_PROCEDURE      : 'Call procedure' | 'Call method';
CALL_PROCEDURE_WITH_RETURN_VALUE : 'Call procedure with return value';
CALL_EXTERNAL_ROUTINE : 'Call external routine';
CALL_EXTERNAL_WITH_RETURN_VALUE : 'Call external with return value';
WITH_RETURN_VALUE   : 'with return value';

OPEN_WINDOW         : 'Open window';
CLOSE_WINDOW        : 'Close window';
CLOSE_ALL_WINDOWS   : 'Close all windows';
CLOSE_TOP_WINDOW    : 'Close top window';
REDRAW_WINDOWS      : 'Redraw windows';
REDRAW_NAMED_FIELDS : 'Redraw named fields';
REDRAW_NUMBERED_FIELDS : 'Redraw numbered fields';
ENABLE_FIELDS       : 'Enable fields';
DISABLE_FIELDS      : 'Disable fields';
SHOW_FIELDS         : 'Show fields';
HIDE_FIELDS         : 'Hide fields';
MAXIMIZED           : 'maximized';
MINIMIZED           : 'minimized';

OPEN_DATA_FILE      : 'Open data file';
CLOSE_DATA_FILE     : 'Close data file';
SET_CURRENT_DATA_FILE : 'Set current data file';
SET_MAIN_FILE       : 'Set main file';
CLEAR_MAIN_FILE     : 'Clear main file';
CLEAR_ALL_FILES     : 'Clear all files';
CREATE_DATA_FILE    : 'Create data file';

SET_CURRENT_LIST    : 'Set current list';
DEFINE_LIST         : 'Define list';
ADD_LINE_TO_LIST    : 'Add line to list';
INSERT_LINE_IN_LIST : 'Insert line in list';
DELETE_LINE_IN_LIST : 'Delete line in list';
REPLACE_LINE_IN_LIST : 'Replace line in list';
CLEAR_LIST          : 'Clear list';
CLEAR_LINE_IN_LIST  : 'Clear line in list';
SELECT_LIST_LINES   : 'Select list line(s)';
DESELECT_LIST_LINES : 'Deselect list line(s)';
SORT_LIST           : 'Sort list';
SEARCH_LIST         : 'Search list';
MERGE_LIST          : 'Merge list';

START_SESSION       : 'Start session';
SET_CURRENT_SESSION : 'Set current session';
COMMIT_CURRENT_SESSION : 'Commit current session';
ROLLBACK_CURRENT_SESSION : 'Rollback current session';
SET_DATABASE_VERSION : 'Set database version';
SET_HOSTNAME        : 'Set hostname';
SET_USERNAME        : 'Set username';
SET_PASSWORD        : 'Set password';
PERFORM_SQL         : 'Perform SQL';
BEGIN_SQL_SCRIPT    : 'Begin SQL script';
END_SQL_SCRIPT      : 'End SQL script';
EXECUTE_SQL_SCRIPT  : 'Execute SQL script';
DECLARE_CURSOR      : 'Declare cursor';
OPEN_CURSOR         : 'Open cursor';
CLOSE_CURSOR        : 'Close cursor';
FETCH_FIRST_ROW     : 'Fetch first row';
FETCH_NEXT_ROW      : 'Fetch next row';
FETCH_LAST_ROW      : 'Fetch last row';
FETCH_PREVIOUS_ROW  : 'Fetch previous row';
FETCH_CURRENT_ROW   : 'Fetch current row';

OK_MESSAGE          : 'OK message';
YES_NO_MESSAGE      : 'Yes/No message';
NO_YES_MESSAGE      : 'No/Yes message';
WORKING_MESSAGE     : 'Working message';
CLOSE_WORKING_MESSAGE : 'Close working message';
MESSAGE_TIMEOUT     : 'Message timeout';
SOUND_BELL          : 'Sound bell';

OPEN_LIBRARY        : 'Open library';
CLOSE_LIBRARY       : 'Close library';
SET_DESIGN_LIBRARY  : 'Set design library';
LAUNCH_PROGRAM      : 'Launch program';
QUIT_ALL_IF_CANCELED : 'Quit all if canceled' | 'Quit all if cancelled';
TRACE_ON            : 'Trace on';
TRACE_OFF           : 'Trace off';
BREAKPOINT          : 'Breakpoint';
START_NORMAL        : 'normal';
START_MINIMIZED     : 'Start program minimized';
START_MAXIMIZED     : 'Start program maximized';

CALL_DLL            : 'Call DLL';
REGISTER_DLL        : 'Register DLL';
LOAD_EXTERNAL_ROUTINE : 'Load external routine';
UNLOAD_EXTERNAL_ROUTINE : 'Unload external routine';

TEST_FOR_VALID_CALCULATION : 'Test for valid calculation';
TEST_FOR_CURRENT_RECORD : 'Test for a current record';
TEST_FOR_UNIQUE_INDEX_VALUE : 'Test for a unique index value';
TEST_FOR_WINDOW_OPEN : 'Test for window open';
TEST_FOR_MENU_INSTALLED : 'Test for menu installed';
TEST_FOR_FIELD_ENABLED : 'Test for field enabled';
TEST_FOR_FIELD_VISIBLE : 'Test for field visible';
TEST_FOR_ONLY_ONE_USER : 'Test for only one user';
TEST_IF_FILE_EXISTS : 'Test if file exists';
TEST_IF_LIST_LINE_SELECTED : 'Test if list line selected';
TEST_CLIPBOARD      : 'Test clipboard';

SET_RETURN_VALUE    : 'Set return value';
SET_EVENT_RECIPIENT : 'Set event recipient';
SET_WINDOW_CONTROL_PROCEDURE : 'Set window control procedure';
SET_LIBRARY_CONTROL_PROCEDURE : 'Set library control procedure';
SET_TIMER_PROCEDURE : 'Set timer procedure';
CLEAR_WINDOW_CONTROL_PROCEDURE : 'Clear window control procedure';
CLEAR_LIBRARY_CONTROL_PROCEDURE : 'Clear library control procedure';
CLEAR_TIMER_PROCEDURE : 'Clear timer procedure';

// Command options
USE_FLD_OF_NAME     : 'Use fld() of name';
REDRAW_FIELD        : 'Redraw field';
ALL_WINDOWS         : 'All windows';

// Function names
ASC_FUNC            : 'asc';
CAP_FUNC            : 'cap';
CHK_FUNC            : 'chk';
CHR_FUNC            : 'chr';
CON_FUNC            : 'con';
LEN_FUNC            : 'len';
LOW_FUNC            : 'low';
MID_FUNC            : 'mid';
POS_FUNC            : 'pos';
UPP_FUNC            : 'upp';

ABS_FUNC            : 'abs';
INT_FUNC            : 'int';
RND_FUNC            : 'rnd';
SQR_FUNC            : 'sqr';
SQRT_FUNC           : 'sqrt';
MOD_FUNC            : 'mod';
MAX_FUNC            : 'max';
MIN_FUNC            : 'min';
SIN_FUNC            : 'sin';
COS_FUNC            : 'cos';
TAN_FUNC            : 'tan';
LOG_FUNC            : 'log';
EXP_FUNC            : 'exp';

YEAR_FUNC           : 'year';
MONTH_FUNC          : 'month';
DAY_FUNC            : 'day';
HOUR_FUNC           : 'hour';
MINUTE_FUNC         : 'minute';
SECOND_FUNC         : 'second';
DAT_FUNC            : 'dat';
TIM_FUNC            : 'tim';

LST_FUNC            : 'lst';
JST_FUNC            : 'jst';

FLD_FUNC            : 'fld';
EVAL_FUNC           : 'eval';
EVALF_FUNC          : 'evalf';
LKP_FUNC            : 'lkp';

// Boolean values
TRUE                : 'true' | 'TRUE' | 'kTrue';
FALSE               : 'false' | 'FALSE' | 'kFalse';
K_NULL              : 'kNull';
HASH_NULL           : '#NULL';

// Operators
PLUS                : '+';
MINUS               : '-';
MULTIPLY            : '*';
DIVIDE              : '/';
MOD                 : 'mod' | 'MOD';
EQUALS              : '=';
LT                  : '<';
LE                  : '<=';
GT                  : '>';
GE                  : '>=';
EQ                  : '=';
NE                  : '<>' | '!=';
AND                 : 'AND' | 'and';
OR                  : 'OR' | 'or';
NOT                 : 'NOT' | 'not';
AMPERSAND           : '&';
PIPE                : '|';

// Delimiters
LPAREN              : '(';
RPAREN              : ')';
LBRACE              : '{';
RBRACE              : '}';
LBRACKET            : '[';
RBRACKET            : ']';
COMMA               : ',';
SEMI                : ';';
SLASH               : '/';

// Hash variables (global scope)
HASH_VAR
    : '#' [A-Z_] [A-Z0-9_]*         // #F, #CT, #MU, #NULL, etc.
    | '#' [0-9]+                     // #1 to #60 (numeric)
    | '#S' [1-5]                     // #S1 to #S5 (string)
    | '#L' [1-8]                     // #L1 to #L8 (list)
    | '#LN'                          // List line number
    | '#TAB'                         // Tab key
    | '#AFTER'                       // After event
    | '#BEFORE'                      // Before event
    | '#T'                           // System time
    | '#D'                           // System date
    ;

// Local variables with % prefix
PERCENT_VAR
    : '%' [A-Za-z_] [A-Za-z0-9_]*
    ;

DOUBLE_PERCENT_VAR
    : '%%' [A-Za-z_] [A-Za-z0-9_]*
    ;

// Identifiers
IDENTIFIER
    : [A-Za-z_] [A-Za-z0-9_]*
    | '$' [A-Za-z_] [A-Za-z0-9_]*   // Notation identifiers like $cinst, $minv
    ;

// String literals
STRING
    : '\'' (~['\r\n] | '\'\'')* '\''
    | '"' (~["\r\n] | '""')* '"'
    ;

// Whitespace
WS
    : [ \t\r\n]+ -> skip
    ;

// Line continuation
LINE_CONTINUATION
    : '\\' '\r'? '\n' -> skip
    ;

NEWLINE
    : '\r'? '\n'
    ;
