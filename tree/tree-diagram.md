```mermaid
graph TD

Start[Opening Reflection]

Start --> A1Q1[Axis 1 Q1: Frustration Response]

A1Q1 --> D1Low[Decision Low]
A1Q1 --> D1Mid[Decision Mid]
A1Q1 --> D1High[Decision High]

D1Low --> A1R1[Reflection Axis 1]
D1Mid --> A1R1
D1High --> A1R1

A1R1 --> A1Q2[Axis 1 Q2: Plans Changed]

A1Q2 --> D2Low[Decision Low]
A1Q2 --> D2Mid[Decision Mid]
A1Q2 --> D2High[Decision High]

D2Low --> A1R2[Reflection Axis1]
D2Mid --> A1R2
D2High --> A1R2

A1R2 --> Bridge1[Bridge Axis1 → Axis2]

Bridge1 --> A2Q1[Axis 2 Q1]

A2Q1 --> D3Low
A2Q1 --> D3Mid
A2Q1 --> D3High

D3Low --> A2R1
D3Mid --> A2R1
D3High --> A2R1

A2R1 --> A2Q2[Axis 2 Q2]

A2Q2 --> D4Low
A2Q2 --> D4Mid
A2Q2 --> D4High

D4Low --> A2R2
D4Mid --> A2R2
D4High --> A2R2

A2R2 --> Bridge2

Bridge2 --> A3Q1

A3Q1 --> D5Low
A3Q1 --> D5Mid
A3Q1 --> D5High

D5Low --> A3R1
D5Mid --> A3R1
D5High --> A3R1

A3R1 --> A3Q2

A3Q2 --> D6Low
A3Q2 --> D6Mid
A3Q2 --> D6High

D6Low --> Summary
D6Mid --> Summary
D6High --> Summary
```