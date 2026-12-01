*** Settings ***
Documentation  collective.behavior.internalnumber keywords, built on the ui_plone<major>.robot keywords.
Resource  ui_plone${PLONE_MAJOR}.robot


*** Keywords ***
I am logged in as manager
    Enable autologin as  Manager
    Set autologin username  ${TEST_USER_ID}

I open the add form of a test type
    Go to  ${PLONE_URL}/++add++testtype
    Wait until page contains element  css=#form-widgets-IInternalNumberBehavior-internal_number

The internal number field contains
    [Arguments]  ${value}
    Textfield value should be  css=#form-widgets-IInternalNumberBehavior-internal_number  ${value}

I fill the test type form
    [Arguments]  ${title}  ${internal_number}
    Input text  css=#form-widgets-IBasic-title  ${title}
    Input text  css=#form-widgets-IInternalNumberBehavior-internal_number  ${internal_number}

The page shows the internal number
    [Arguments]  ${value}
    Wait until page contains element  css=#form-widgets-IInternalNumberBehavior-internal_number
    Element should contain  css=#form-widgets-IInternalNumberBehavior-internal_number  ${value}

The internal number field has the error
    [Arguments]  ${text}
    Wait until element contains  css=#formfield-form-widgets-IInternalNumberBehavior-internal_number  ${text}
