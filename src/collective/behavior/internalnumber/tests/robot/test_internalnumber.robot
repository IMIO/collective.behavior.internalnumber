*** Settings ***
Documentation  Internal number behavior: default value, numbering, uniqueness, control panel.
...            The robot layer numbers testtype items "TT-<number>" from 5, unique; tt1 has "AA123".
Resource  internalnumber.robot
Test Setup  Run keywords  Open test browser  AND  I am logged in as manager
Test Teardown  Close all browsers


*** Test Cases ***
The add form proposes the next number
    I open the add form of a test type
    The internal number field contains  TT-5

Adding an item increments the number
    I open the add form of a test type
    I fill the test type form  First item  TT-5
    Save the form
    The page is not an error
    The page shows the internal number  TT-5
    I open the add form of a test type
    The internal number field contains  TT-6

A used internal number is refused
    I open the add form of a test type
    I fill the test type form  Duplicate  AA123
    Save the form
    The internal number field has the error  is already used in
    The internal number field has the error  My content

An item keeps its own internal number on edit
    Go to  ${PLONE_URL}/tt1/edit
    Wait until page contains element  css=#form-widgets-IInternalNumberBehavior-internal_number
    The internal number field contains  AA123
    Save the form
    The page is not an error
    The page shows the internal number  AA123

The control panel shows the configuration
    Go to  ${PLONE_URL}/@@internalnumber-settings
    The page is not an error
    Page should contain  Internal number behavior configuration
    Wait until page contains element  css=input[value="string:TT-\${number}"]
