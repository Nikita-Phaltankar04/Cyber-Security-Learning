# TEST CASES

Run these tests and record the actual result on your computer.

| No. | Test | Input / Action | Expected result |
|---|---|---|---|
| 1 | Empty password | Click Check Strength with empty input | Not checked |
| 2 | Short password | `abc` | Weak |
| 3 | Medium example | `Hello123` | Medium or Weak according to checklist |
| 4 | Strong example | `Hello@12345XYZ` | Strong |
| 5 | Generate default | Length `16`, click Generate | A 16-character password appears |
| 6 | Minimum length | Length `8` | An 8-character password appears |
| 7 | Invalid length | Length `5` | Error message |
| 8 | Hash demo | Enter `hello`, click SHA-256 | A 64-character hexadecimal digest appears |
| 9 | Copy | Generate then click Copy | Confirmation message |

Note: Strength categories are based on the project's simple scoring rule. Test results can vary if inputs change.
