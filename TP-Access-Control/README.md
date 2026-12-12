# Access control lab

Run `python3 access_lab.py`. The four functions isolate the policy decisions so that changing a subject, resource, or action gives a new experiment without creating operating-system accounts.

| Model | Question answered | Example result |
| --- | --- | --- |
| DAC | Do owner, group, or other mode bits grant this action? | Alice owns `payroll` (0640), so she may read and write. |
| MAC | Does the security label allow this information flow? | Secret Alice may read a confidential file but cannot write down to it. |
| RBAC | Does any assigned role grant the action in this area? | A developer may read reports but cannot edit them. |
| ABAC | Do department, clearance, time, and action all match? | Finance Alice may read a Finance report at 14:00; at 22:00 she cannot. |

For a path such as `vault/payroll`, DAC also needs execute permission on every parent directory. A readable file inside a nontraversable directory is inaccessible. In a real system, a request passes only when every enforced layer grants it; a DAC denial still blocks a MAC allowance. This script models policy decisions, not kernel enforcement or SELinux configuration.
