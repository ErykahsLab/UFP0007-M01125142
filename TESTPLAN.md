This test plan describes how the Lab equipment loans system was tested to ensure it works,
the tesing mostly focuses on equipment management, borrowing, returning, searching, updating
and handling invalid inputs.

Testing objectives
-Check that can be displyed
-check that equipment can be borrowed and returned
-Check that equipment information can be updated
-Check that equipment can be searched using its ID
-Check that invalid inputs are handled without crashing the program
-Check that equipment data is saved and loaded correctly


Test Cases     
Test ID        Feature             Test description                         Expected result                           Result Status
01             Display             View all equipment                       All equipment is displayed                Pass
02             Borrow              Borrow available equipment               Status changes to borrowed                Pass
03             Borrow              Borrow already borrowed equipment        Borrowing is rejected                     Pass
04             Return              Return borrowed equipment                Status changes to Available               Pass
05             Update              Change equipment condition               Condition is updated successfully         Pass
06             Update              Change equipment status                  Status is updated successfully            Pass
07             Search              Search equipment using valid ID          Matching equipment displayed              Pass
08             Search              Search equipment using invalid ID        "Equipment not found" message displayed   Pass
09             Input Validation    Enter letters instead of menu number     Error message appears without crashing    Pass
10             Exit                Select the exit option                   Program terminates correctly              Pass

Testing will help identify errors and confirm that the system performs its 
required functions correctly.