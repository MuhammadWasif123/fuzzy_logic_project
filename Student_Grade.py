import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
# Inputs define kar rahe hain
assignment_quality = ctrl.Antecedent(np.arange(0, 11, 1), 'assignment_quality')
project_quality = ctrl.Antecedent(np.arange(0, 11, 1), 'project_quality')
grade = ctrl.Consequent(np.arange(0, 101, 1), 'grade')
# Automatic membership functions
assignment_quality.automf(3)
project_quality.automf(3)
# Grade ke membership functions
grade['C'] = fuzz.trimf(grade.universe, [0, 0, 50])
grade['B'] = fuzz.trimf(grade.universe, [0, 50, 100])
grade['A'] = fuzz.trimf(grade.universe, [50, 100, 100])
# Fuzzy rules
rule1 = ctrl.Rule(assignment_quality['good'] | project_quality['good'], grade['A'])
rule2 = ctrl.Rule(assignment_quality['average'] | project_quality['average'], grade['B'])
rule3 = ctrl.Rule(assignment_quality['poor'] & project_quality['poor'], grade['C'])
# Control system banate hain
grading_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
grading = ctrl.ControlSystemSimulation(grading_ctrl)
# Control system banate hain
grading_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
grading = ctrl.ControlSystemSimulation(grading_ctrl)
# Compute karte hain
grading.compute()

# Output
print(f"Expected Grade: {grading.output['grade']}")