Last updated: 2026-12-07

# مكتبة optlang للغة APL

مكتبة optlang للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `optlang`.

## التثبيت

```
عمار مكتبة تحميل optlang
```

أو من داخل مشروعك:

```apl
استورد optlang
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `optlang`، فلازم تكون متسطبة:

```
pip install optlang
```

## الكلمات اللي بتضيفها

**173 عنصراً عربياً** (الدوال: 125، الثوابت: 48).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_فاريابل` | `optlang.glpk_exact_interface.Variable` | دالة |
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_كونسترينت` | `optlang.glpk_exact_interface.Constraint` | دالة |
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_كونفيجوراتيون` | `optlang.glpk_exact_interface.Configuration` | دالة |
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_موديل` | `optlang.glpk_exact_interface.Model` | دالة |
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_وبجيكتيف` | `optlang.glpk_exact_interface.Objective` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_فاريابل` | `optlang.glpk_interface.Variable` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_فاريابل_ضبط_باوندس` | `optlang.glpk_interface.Variable.set_bounds` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_كونسترينت` | `optlang.glpk_interface.Constraint` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_كونسترينت_جلب_لينير_كويفيسينتس` | `optlang.glpk_interface.Constraint.get_linear_coefficients` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_كونسترينت_ضبط_لينير_كويفيسينتس` | `optlang.glpk_interface.Constraint.set_linear_coefficients` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_كونفيجوراتيون` | `optlang.glpk_interface.Configuration` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_موديل` | `optlang.glpk_interface.Model` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_موديل_إلى_لب` | `optlang.glpk_interface.Model.to_lp` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_موديل_فروم_لب` | `optlang.glpk_interface.Model.from_lp` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_وبجيكتيف` | `optlang.glpk_interface.Objective` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_وبجيكتيف_جلب_لينير_كويفيسينتس` | `optlang.glpk_interface.Objective.get_linear_coefficients` | دالة |
| `وبتلانج_جلبك_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس` | `optlang.glpk_interface.Objective.set_linear_coefficients` | دالة |
| `وبتلانج_دواليتي_كونفيرت_لينير_بروبليم_إلى_دوال` | `optlang.duality.convert_linear_problem_to_dual` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم` | `optlang.scipy_interface.Problem` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_أضف_فاريابل` | `optlang.scipy_interface.Problem.add_variable` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_أضف_كونسترينت` | `optlang.scipy_interface.Problem.add_constraint` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_احذف_فاريابل` | `optlang.scipy_interface.Problem.remove_variable` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_احذف_كونسترينت` | `optlang.scipy_interface.Problem.remove_constraint` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_تشانج_فار_اسم` | `optlang.scipy_interface.Problem.change_var_name` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_تشانج_كونسترينت_اسم` | `optlang.scipy_interface.Problem.change_constraint_name` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_جلب_فار_بريمال` | `optlang.scipy_interface.Problem.get_var_primal` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_جلب_فار_دوال` | `optlang.scipy_interface.Problem.get_var_dual` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_جلب_كونسترينت_سلاك` | `optlang.scipy_interface.Problem.get_constraint_slack` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_ضبط_فاريابل_باوندس` | `optlang.scipy_interface.Problem.set_variable_bounds` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_ضبط_كونسترينت_باوند` | `optlang.scipy_interface.Problem.set_constraint_bound` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_بروبليم_وبتيميز` | `optlang.scipy_interface.Problem.optimize` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_فاريابل` | `optlang.scipy_interface.Variable` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_فاريابل_ضبط_باوندس` | `optlang.scipy_interface.Variable.set_bounds` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_كونسترينت` | `optlang.scipy_interface.Constraint` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_كونسترينت_جلب_لينير_كويفيسينتس` | `optlang.scipy_interface.Constraint.get_linear_coefficients` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_كونسترينت_ضبط_لينير_كويفيسينتس` | `optlang.scipy_interface.Constraint.set_linear_coefficients` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_كونسترينت_كويفيسينت_قاموس` | `optlang.scipy_interface.Constraint.coefficient_dict` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_كونفيجوراتيون` | `optlang.scipy_interface.Configuration` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_موديل` | `optlang.scipy_interface.Model` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_وبجيكتيف` | `optlang.scipy_interface.Objective` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_وبجيكتيف_جلب_لينير_كويفيسينتس` | `optlang.scipy_interface.Objective.get_linear_coefficients` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس` | `optlang.scipy_interface.Objective.set_linear_coefficients` | دالة |
| `وبتلانج_سيبي_ينتيرفاك_وبجيكتيف_كويفيسينت_قاموس` | `optlang.scipy_interface.Objective.coefficient_dict` | دالة |
| `وبتلانج_سيمبوليكس_أضف` | `optlang.symbolics.add` | دالة |
| `وبتلانج_سيمبوليكس_سيمبول` | `optlang.symbolics.Symbol` | دالة |
| `وبتلانج_سيمبوليكس_مول` | `optlang.symbolics.mul` | دالة |
| `وبتلانج_كونتينير_كونتينير` | `optlang.container.Container` | دالة |
| `وبتلانج_كونتينير_كونتينير_ألحق` | `optlang.container.Container.append` | دالة |
| `وبتلانج_كونتينير_كونتينير_امسح` | `optlang.container.Container.clear` | دالة |
| `وبتلانج_كونتينير_كونتينير_جلب` | `optlang.container.Container.get` | دالة |
| `وبتلانج_كونتينير_كونتينير_حدّث_مفتاح` | `optlang.container.Container.update_key` | دالة |
| `وبتلانج_كونتينير_كونتينير_عناصر` | `optlang.container.Container.items` | دالة |
| `وبتلانج_كونتينير_كونتينير_فرومكيس` | `optlang.container.Container.fromkeys` | دالة |
| `وبتلانج_كونتينير_كونتينير_قيم` | `optlang.container.Container.values` | دالة |
| `وبتلانج_كونتينير_كونتينير_مدّد` | `optlang.container.Container.extend` | دالة |
| `وبتلانج_كونتينير_كونتينير_مفاتيح` | `optlang.container.Container.keys` | دالة |
| `وبتلانج_كونتينير_كونتينير_يتيرفالويس` | `optlang.container.Container.itervalues` | دالة |
| `وبتلانج_كونتينير_كونتينير_يتيركيس` | `optlang.container.Container.iterkeys` | دالة |
| `وبتلانج_كونتينير_كونتينير_يتيريتيمس` | `optlang.container.Container.iteritems` | دالة |
| `وبتلانج_كونتينير_كونتينير_يملك_مفتاح` | `optlang.container.Container.has_key` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_سبارس_بروبليم` | `optlang.matrix_interface.SparseProblem` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_فاريابل` | `optlang.matrix_interface.Variable` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_كونسترينت` | `optlang.matrix_interface.Constraint` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_كونسترينت_جلب_لينير_كويفيسينتس` | `optlang.matrix_interface.Constraint.get_linear_coefficients` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_كونسترينت_ضبط_لينير_كويفيسينتس` | `optlang.matrix_interface.Constraint.set_linear_coefficients` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_كونفيجوراتيون` | `optlang.matrix_interface.Configuration` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم` | `optlang.matrix_interface.MatrixProblem` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_افتراضي_سيتينجس` | `optlang.matrix_interface.MatrixProblem.default_settings` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_برون` | `optlang.matrix_interface.MatrixProblem.prune` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_بويلد` | `optlang.matrix_interface.MatrixProblem.build` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_ريسيت` | `optlang.matrix_interface.MatrixProblem.reset` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_رينام_فاريابل` | `optlang.matrix_interface.MatrixProblem.rename_variable` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_رينام_كونسترينت` | `optlang.matrix_interface.MatrixProblem.rename_constraint` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_ستيل_فاليد` | `optlang.matrix_interface.MatrixProblem.still_valid` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_سولف` | `optlang.matrix_interface.MatrixProblem.solve` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_موديل` | `optlang.matrix_interface.Model` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_موديل_فروم_لب` | `optlang.matrix_interface.Model.from_lp` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_موديل_وبتيميز` | `optlang.matrix_interface.Model.optimize` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_وبجيكتيف` | `optlang.matrix_interface.Objective` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_وبجيكتيف_جلب_لينير_كويفيسينتس` | `optlang.matrix_interface.Objective.get_linear_coefficients` | دالة |
| `وبتلانج_ماتريكس_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس` | `optlang.matrix_interface.Objective.set_linear_coefficients` | دالة |
| `وبتلانج_وتيل_بارس_يكسبر` | `optlang.util.parse_expr` | دالة |
| `وبتلانج_وتيل_تيمبوراري_فيلينام` | `optlang.util.TemporaryFilename` | دالة |
| `وبتلانج_وتيل_جلبك_اقرأ_كبليكس` | `optlang.util.glpk_read_cplex` | دالة |
| `وبتلانج_وتيل_سولف_ويث_جلبسول` | `optlang.util.solve_with_glpsol` | دالة |
| `وبتلانج_وتيل_سولفير_توليرانسيس` | `optlang.util.SolverTolerances` | دالة |
| `وبتلانج_وتيل_سولفير_توليرانسيس_إلى_قاموس` | `optlang.util.SolverTolerances.to_dict` | دالة |
| `وبتلانج_وتيل_قائمة_افيلابل_سولفيرس` | `optlang.util.list_available_solvers` | دالة |
| `وبتلانج_وتيل_ميثود_ينهيريتدوكسترينج` | `optlang.util.method_inheritdocstring` | دالة |
| `وبتلانج_وتيل_هل_نوميريك` | `optlang.util.is_numeric` | دالة |
| `وبتلانج_وتيل_يكسبر_إلى_جسون` | `optlang.util.expr_to_json` | دالة |
| `وبتلانج_وتيل_ينهيريتدوكسترينج` | `optlang.util.inheritdocstring` | دالة |
| `وبتلانج_يكسبريسيون_بارسينج_بارس_وبتيميزاتيون_يكسبريسيون` | `optlang.expression_parsing.parse_optimization_expression` | دالة |
| `وبتلانج_يكسيبتيونس_سولفير_خطأ` | `optlang.exceptions.SolverError` | دالة |
| `وبتلانج_يكسيبتيونس_كونتينير_الريدي_يحتوي` | `optlang.exceptions.ContainerAlreadyContains` | دالة |
| `وبتلانج_يكسيبتيونس_ينديكاتور_كونسترينتس_نوت_سوبورتيد` | `optlang.exceptions.IndicatorConstraintsNotSupported` | دالة |
| `وبتلانج_ينتيرفاك_فاريابل` | `optlang.interface.Variable` | دالة |
| `وبتلانج_ينتيرفاك_فاريابل_إلى_جسون` | `optlang.interface.Variable.to_json` | دالة |
| `وبتلانج_ينتيرفاك_فاريابل_ضبط_باوندس` | `optlang.interface.Variable.set_bounds` | دالة |
| `وبتلانج_ينتيرفاك_فاريابل_فروم_جسون` | `optlang.interface.Variable.from_json` | دالة |
| `وبتلانج_ينتيرفاك_فاريابل_كلون` | `optlang.interface.Variable.clone` | دالة |
| `وبتلانج_ينتيرفاك_كونسترينت` | `optlang.interface.Constraint` | دالة |
| `وبتلانج_ينتيرفاك_كونسترينت_إلى_جسون` | `optlang.interface.Constraint.to_json` | دالة |
| `وبتلانج_ينتيرفاك_كونسترينت_فروم_جسون` | `optlang.interface.Constraint.from_json` | دالة |
| `وبتلانج_ينتيرفاك_كونسترينت_كلون` | `optlang.interface.Constraint.clone` | دالة |
| `وبتلانج_ينتيرفاك_كونفيجوراتيون` | `optlang.interface.Configuration` | دالة |
| `وبتلانج_ينتيرفاك_كونفيجوراتيون_كلون` | `optlang.interface.Configuration.clone` | دالة |
| `وبتلانج_ينتيرفاك_ماثيماتيكال_بروجرامينج_كونفيجوراتيون` | `optlang.interface.MathematicalProgrammingConfiguration` | دالة |
| `وبتلانج_ينتيرفاك_موديل` | `optlang.interface.Model` | دالة |
| `وبتلانج_ينتيرفاك_موديل_أضف` | `optlang.interface.Model.add` | دالة |
| `وبتلانج_ينتيرفاك_موديل_إلى_جسون` | `optlang.interface.Model.to_json` | دالة |
| `وبتلانج_ينتيرفاك_موديل_احذف` | `optlang.interface.Model.remove` | دالة |
| `وبتلانج_ينتيرفاك_موديل_حدّث` | `optlang.interface.Model.update` | دالة |
| `وبتلانج_ينتيرفاك_موديل_فروم_جسون` | `optlang.interface.Model.from_json` | دالة |
| `وبتلانج_ينتيرفاك_موديل_كلون` | `optlang.interface.Model.clone` | دالة |
| `وبتلانج_ينتيرفاك_موديل_وبتيميز` | `optlang.interface.Model.optimize` | دالة |
| `وبتلانج_ينتيرفاك_وبتيميزاتيون_يكسبريسيون` | `optlang.interface.OptimizationExpression` | دالة |
| `وبتلانج_ينتيرفاك_وبتيميزاتيون_يكسبريسيون_جلب_لينير_كويفيسينتس` | `optlang.interface.OptimizationExpression.get_linear_coefficients` | دالة |
| `وبتلانج_ينتيرفاك_وبتيميزاتيون_يكسبريسيون_ضبط_لينير_كويفيسينتس` | `optlang.interface.OptimizationExpression.set_linear_coefficients` | دالة |
| `وبتلانج_ينتيرفاك_وبجيكتيف` | `optlang.interface.Objective` | دالة |
| `وبتلانج_ينتيرفاك_وبجيكتيف_إلى_جسون` | `optlang.interface.Objective.to_json` | دالة |
| `وبتلانج_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس` | `optlang.interface.Objective.set_linear_coefficients` | دالة |
| `وبتلانج_ينتيرفاك_وبجيكتيف_فروم_جسون` | `optlang.interface.Objective.from_json` | دالة |
| `وبتلانج_ينتيرفاك_وبجيكتيف_كلون` | `optlang.interface.Objective.clone` | دالة |
| `وبتلانج_ينتيرفاك_يفولوتيوناري_وبتيميزاتيون_كونفيجوراتيون` | `optlang.interface.EvolutionaryOptimizationConfiguration` | دالة |
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_GLP_SF_AUTO` | `optlang.glpk_exact_interface.GLP_SF_AUTO` | ثابت |
| `وبتلانج_جلبك_يكساكت_ينتيرفاك_GLP_يتمليم` | `optlang.glpk_exact_interface.GLP_ETMLIM` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_BV` | `optlang.glpk_interface.GLP_BV` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_CV` | `optlang.glpk_interface.GLP_CV` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_DB` | `optlang.glpk_interface.GLP_DB` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_FEAS` | `optlang.glpk_interface.GLP_FEAS` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_FR` | `optlang.glpk_interface.GLP_FR` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_FX` | `optlang.glpk_interface.GLP_FX` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_IV` | `optlang.glpk_interface.GLP_IV` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_LO` | `optlang.glpk_interface.GLP_LO` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_MAX` | `optlang.glpk_interface.GLP_MAX` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_MIN` | `optlang.glpk_interface.GLP_MIN` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_MSG_ALL` | `optlang.glpk_interface.GLP_MSG_ALL` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_MSG_ERR` | `optlang.glpk_interface.GLP_MSG_ERR` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_MSG_OFF` | `optlang.glpk_interface.GLP_MSG_OFF` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_MSG_ON` | `optlang.glpk_interface.GLP_MSG_ON` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_OFF` | `optlang.glpk_interface.GLP_OFF` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_ON` | `optlang.glpk_interface.GLP_ON` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_OPT` | `optlang.glpk_interface.GLP_OPT` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_SF_AUTO` | `optlang.glpk_interface.GLP_SF_AUTO` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_UNBND` | `optlang.glpk_interface.GLP_UNBND` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_UNDEF` | `optlang.glpk_interface.GLP_UNDEF` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_UP` | `optlang.glpk_interface.GLP_UP` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_نوفيس` | `optlang.glpk_interface.GLP_NOFEAS` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_يتمليم` | `optlang.glpk_interface.GLP_ETMLIM` | ثابت |
| `وبتلانج_جلبك_ينتيرفاك_GLP_ينفيس` | `optlang.glpk_interface.GLP_INFEAS` | ثابت |
| `وبتلانج_سيمبوليكس_USE_سيمينجين` | `optlang.symbolics.USE_SYMENGINE` | ثابت |
| `وبتلانج_سيمبوليكس_سيمينجين_بريفيرينك` | `optlang.symbolics.SYMENGINE_PREFERENCE` | ثابت |
| `وبتلانج_ينتيرفاك_NODE_LIMIT` | `optlang.interface.NODE_LIMIT` | ثابت |
| `وبتلانج_ينتيرفاك_TIME_LIMIT` | `optlang.interface.TIME_LIMIT` | ثابت |
| `وبتلانج_ينتيرفاك_ابورتيد` | `optlang.interface.ABORTED` | ثابت |
| `وبتلانج_ينتيرفاك_سبيسيال` | `optlang.interface.SPECIAL` | ثابت |
| `وبتلانج_ينتيرفاك_سوبوبتيمال` | `optlang.interface.SUBOPTIMAL` | ثابت |
| `وبتلانج_ينتيرفاك_سولوتيون_LIMIT` | `optlang.interface.SOLUTION_LIMIT` | ثابت |
| `وبتلانج_ينتيرفاك_فيسيبل` | `optlang.interface.FEASIBLE` | ثابت |
| `وبتلانج_ينتيرفاك_كوتوف` | `optlang.interface.CUTOFF` | ثابت |
| `وبتلانج_ينتيرفاك_لوديد` | `optlang.interface.LOADED` | ثابت |
| `وبتلانج_ينتيرفاك_ميموري_LIMIT` | `optlang.interface.MEMORY_LIMIT` | ثابت |
| `وبتلانج_ينتيرفاك_نوفيسيبل` | `optlang.interface.NOFEASIBLE` | ثابت |
| `وبتلانج_ينتيرفاك_نوميريك` | `optlang.interface.NUMERIC` | ثابت |
| `وبتلانج_ينتيرفاك_وبتيمال` | `optlang.interface.OPTIMAL` | ثابت |
| `وبتلانج_ينتيرفاك_ونباونديد` | `optlang.interface.UNBOUNDED` | ثابت |
| `وبتلانج_ينتيرفاك_ونديفينيد` | `optlang.interface.UNDEFINED` | ثابت |
| `وبتلانج_ينتيرفاك_يتيراتيون_LIMIT` | `optlang.interface.ITERATION_LIMIT` | ثابت |
| `وبتلانج_ينتيرفاك_ينبروجريس` | `optlang.interface.INPROGRESS` | ثابت |
| `وبتلانج_ينتيرفاك_ينتيروبتيد` | `optlang.interface.INTERRUPTED` | ثابت |
| `وبتلانج_ينتيرفاك_ينفيسيبل` | `optlang.interface.INFEASIBLE` | ثابت |
| `وبتلانج_ينتيرفاك_ينفيسيبل_OR_ونباونديد` | `optlang.interface.INFEASIBLE_OR_UNBOUNDED` | ثابت |
