"""مولّد تلقائياً — مكتبة optlang لـ APL.

مكتبة optlang للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية optlang، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPTLANG_FUNCS = {
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_فاريابل": "optlang.glpk_exact_interface.Variable",
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_كونسترينت": "optlang.glpk_exact_interface.Constraint",
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_كونفيجوراتيون": "optlang.glpk_exact_interface.Configuration",
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_موديل": "optlang.glpk_exact_interface.Model",
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_وبجيكتيف": "optlang.glpk_exact_interface.Objective",
    "وبتلانج_جلبك_ينتيرفاك_فاريابل": "optlang.glpk_interface.Variable",
    "وبتلانج_جلبك_ينتيرفاك_فاريابل_ضبط_باوندس": "optlang.glpk_interface.Variable.set_bounds",
    "وبتلانج_جلبك_ينتيرفاك_كونسترينت": "optlang.glpk_interface.Constraint",
    "وبتلانج_جلبك_ينتيرفاك_كونسترينت_جلب_لينير_كويفيسينتس": "optlang.glpk_interface.Constraint.get_linear_coefficients",
    "وبتلانج_جلبك_ينتيرفاك_كونسترينت_ضبط_لينير_كويفيسينتس": "optlang.glpk_interface.Constraint.set_linear_coefficients",
    "وبتلانج_جلبك_ينتيرفاك_كونفيجوراتيون": "optlang.glpk_interface.Configuration",
    "وبتلانج_جلبك_ينتيرفاك_موديل": "optlang.glpk_interface.Model",
    "وبتلانج_جلبك_ينتيرفاك_موديل_إلى_لب": "optlang.glpk_interface.Model.to_lp",
    "وبتلانج_جلبك_ينتيرفاك_موديل_فروم_لب": "optlang.glpk_interface.Model.from_lp",
    "وبتلانج_جلبك_ينتيرفاك_وبجيكتيف": "optlang.glpk_interface.Objective",
    "وبتلانج_جلبك_ينتيرفاك_وبجيكتيف_جلب_لينير_كويفيسينتس": "optlang.glpk_interface.Objective.get_linear_coefficients",
    "وبتلانج_جلبك_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس": "optlang.glpk_interface.Objective.set_linear_coefficients",
    "وبتلانج_دواليتي_كونفيرت_لينير_بروبليم_إلى_دوال": "optlang.duality.convert_linear_problem_to_dual",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم": "optlang.scipy_interface.Problem",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_أضف_فاريابل": "optlang.scipy_interface.Problem.add_variable",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_أضف_كونسترينت": "optlang.scipy_interface.Problem.add_constraint",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_احذف_فاريابل": "optlang.scipy_interface.Problem.remove_variable",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_احذف_كونسترينت": "optlang.scipy_interface.Problem.remove_constraint",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_تشانج_فار_اسم": "optlang.scipy_interface.Problem.change_var_name",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_تشانج_كونسترينت_اسم": "optlang.scipy_interface.Problem.change_constraint_name",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_جلب_فار_بريمال": "optlang.scipy_interface.Problem.get_var_primal",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_جلب_فار_دوال": "optlang.scipy_interface.Problem.get_var_dual",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_جلب_كونسترينت_سلاك": "optlang.scipy_interface.Problem.get_constraint_slack",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_ضبط_فاريابل_باوندس": "optlang.scipy_interface.Problem.set_variable_bounds",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_ضبط_كونسترينت_باوند": "optlang.scipy_interface.Problem.set_constraint_bound",
    "وبتلانج_سيبي_ينتيرفاك_بروبليم_وبتيميز": "optlang.scipy_interface.Problem.optimize",
    "وبتلانج_سيبي_ينتيرفاك_فاريابل": "optlang.scipy_interface.Variable",
    "وبتلانج_سيبي_ينتيرفاك_فاريابل_ضبط_باوندس": "optlang.scipy_interface.Variable.set_bounds",
    "وبتلانج_سيبي_ينتيرفاك_كونسترينت": "optlang.scipy_interface.Constraint",
    "وبتلانج_سيبي_ينتيرفاك_كونسترينت_جلب_لينير_كويفيسينتس": "optlang.scipy_interface.Constraint.get_linear_coefficients",
    "وبتلانج_سيبي_ينتيرفاك_كونسترينت_ضبط_لينير_كويفيسينتس": "optlang.scipy_interface.Constraint.set_linear_coefficients",
    "وبتلانج_سيبي_ينتيرفاك_كونسترينت_كويفيسينت_قاموس": "optlang.scipy_interface.Constraint.coefficient_dict",
    "وبتلانج_سيبي_ينتيرفاك_كونفيجوراتيون": "optlang.scipy_interface.Configuration",
    "وبتلانج_سيبي_ينتيرفاك_موديل": "optlang.scipy_interface.Model",
    "وبتلانج_سيبي_ينتيرفاك_وبجيكتيف": "optlang.scipy_interface.Objective",
    "وبتلانج_سيبي_ينتيرفاك_وبجيكتيف_جلب_لينير_كويفيسينتس": "optlang.scipy_interface.Objective.get_linear_coefficients",
    "وبتلانج_سيبي_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس": "optlang.scipy_interface.Objective.set_linear_coefficients",
    "وبتلانج_سيبي_ينتيرفاك_وبجيكتيف_كويفيسينت_قاموس": "optlang.scipy_interface.Objective.coefficient_dict",
    "وبتلانج_سيمبوليكس_أضف": "optlang.symbolics.add",
    "وبتلانج_سيمبوليكس_سيمبول": "optlang.symbolics.Symbol",
    "وبتلانج_سيمبوليكس_مول": "optlang.symbolics.mul",
    "وبتلانج_كونتينير_كونتينير": "optlang.container.Container",
    "وبتلانج_كونتينير_كونتينير_ألحق": "optlang.container.Container.append",
    "وبتلانج_كونتينير_كونتينير_امسح": "optlang.container.Container.clear",
    "وبتلانج_كونتينير_كونتينير_جلب": "optlang.container.Container.get",
    "وبتلانج_كونتينير_كونتينير_حدّث_مفتاح": "optlang.container.Container.update_key",
    "وبتلانج_كونتينير_كونتينير_عناصر": "optlang.container.Container.items",
    "وبتلانج_كونتينير_كونتينير_فرومكيس": "optlang.container.Container.fromkeys",
    "وبتلانج_كونتينير_كونتينير_قيم": "optlang.container.Container.values",
    "وبتلانج_كونتينير_كونتينير_مدّد": "optlang.container.Container.extend",
    "وبتلانج_كونتينير_كونتينير_مفاتيح": "optlang.container.Container.keys",
    "وبتلانج_كونتينير_كونتينير_يتيرفالويس": "optlang.container.Container.itervalues",
    "وبتلانج_كونتينير_كونتينير_يتيركيس": "optlang.container.Container.iterkeys",
    "وبتلانج_كونتينير_كونتينير_يتيريتيمس": "optlang.container.Container.iteritems",
    "وبتلانج_كونتينير_كونتينير_يملك_مفتاح": "optlang.container.Container.has_key",
    "وبتلانج_ماتريكس_ينتيرفاك_سبارس_بروبليم": "optlang.matrix_interface.SparseProblem",
    "وبتلانج_ماتريكس_ينتيرفاك_فاريابل": "optlang.matrix_interface.Variable",
    "وبتلانج_ماتريكس_ينتيرفاك_كونسترينت": "optlang.matrix_interface.Constraint",
    "وبتلانج_ماتريكس_ينتيرفاك_كونسترينت_جلب_لينير_كويفيسينتس": "optlang.matrix_interface.Constraint.get_linear_coefficients",
    "وبتلانج_ماتريكس_ينتيرفاك_كونسترينت_ضبط_لينير_كويفيسينتس": "optlang.matrix_interface.Constraint.set_linear_coefficients",
    "وبتلانج_ماتريكس_ينتيرفاك_كونفيجوراتيون": "optlang.matrix_interface.Configuration",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم": "optlang.matrix_interface.MatrixProblem",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_افتراضي_سيتينجس": "optlang.matrix_interface.MatrixProblem.default_settings",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_برون": "optlang.matrix_interface.MatrixProblem.prune",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_بويلد": "optlang.matrix_interface.MatrixProblem.build",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_ريسيت": "optlang.matrix_interface.MatrixProblem.reset",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_رينام_فاريابل": "optlang.matrix_interface.MatrixProblem.rename_variable",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_رينام_كونسترينت": "optlang.matrix_interface.MatrixProblem.rename_constraint",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_ستيل_فاليد": "optlang.matrix_interface.MatrixProblem.still_valid",
    "وبتلانج_ماتريكس_ينتيرفاك_ماتريكس_بروبليم_سولف": "optlang.matrix_interface.MatrixProblem.solve",
    "وبتلانج_ماتريكس_ينتيرفاك_موديل": "optlang.matrix_interface.Model",
    "وبتلانج_ماتريكس_ينتيرفاك_موديل_فروم_لب": "optlang.matrix_interface.Model.from_lp",
    "وبتلانج_ماتريكس_ينتيرفاك_موديل_وبتيميز": "optlang.matrix_interface.Model.optimize",
    "وبتلانج_ماتريكس_ينتيرفاك_وبجيكتيف": "optlang.matrix_interface.Objective",
    "وبتلانج_ماتريكس_ينتيرفاك_وبجيكتيف_جلب_لينير_كويفيسينتس": "optlang.matrix_interface.Objective.get_linear_coefficients",
    "وبتلانج_ماتريكس_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس": "optlang.matrix_interface.Objective.set_linear_coefficients",
    "وبتلانج_وتيل_بارس_يكسبر": "optlang.util.parse_expr",
    "وبتلانج_وتيل_تيمبوراري_فيلينام": "optlang.util.TemporaryFilename",
    "وبتلانج_وتيل_جلبك_اقرأ_كبليكس": "optlang.util.glpk_read_cplex",
    "وبتلانج_وتيل_سولف_ويث_جلبسول": "optlang.util.solve_with_glpsol",
    "وبتلانج_وتيل_سولفير_توليرانسيس": "optlang.util.SolverTolerances",
    "وبتلانج_وتيل_سولفير_توليرانسيس_إلى_قاموس": "optlang.util.SolverTolerances.to_dict",
    "وبتلانج_وتيل_قائمة_افيلابل_سولفيرس": "optlang.util.list_available_solvers",
    "وبتلانج_وتيل_ميثود_ينهيريتدوكسترينج": "optlang.util.method_inheritdocstring",
    "وبتلانج_وتيل_هل_نوميريك": "optlang.util.is_numeric",
    "وبتلانج_وتيل_يكسبر_إلى_جسون": "optlang.util.expr_to_json",
    "وبتلانج_وتيل_ينهيريتدوكسترينج": "optlang.util.inheritdocstring",
    "وبتلانج_يكسبريسيون_بارسينج_بارس_وبتيميزاتيون_يكسبريسيون": "optlang.expression_parsing.parse_optimization_expression",
    "وبتلانج_يكسيبتيونس_سولفير_خطأ": "optlang.exceptions.SolverError",
    "وبتلانج_يكسيبتيونس_كونتينير_الريدي_يحتوي": "optlang.exceptions.ContainerAlreadyContains",
    "وبتلانج_يكسيبتيونس_ينديكاتور_كونسترينتس_نوت_سوبورتيد": "optlang.exceptions.IndicatorConstraintsNotSupported",
    "وبتلانج_ينتيرفاك_فاريابل": "optlang.interface.Variable",
    "وبتلانج_ينتيرفاك_فاريابل_إلى_جسون": "optlang.interface.Variable.to_json",
    "وبتلانج_ينتيرفاك_فاريابل_ضبط_باوندس": "optlang.interface.Variable.set_bounds",
    "وبتلانج_ينتيرفاك_فاريابل_فروم_جسون": "optlang.interface.Variable.from_json",
    "وبتلانج_ينتيرفاك_فاريابل_كلون": "optlang.interface.Variable.clone",
    "وبتلانج_ينتيرفاك_كونسترينت": "optlang.interface.Constraint",
    "وبتلانج_ينتيرفاك_كونسترينت_إلى_جسون": "optlang.interface.Constraint.to_json",
    "وبتلانج_ينتيرفاك_كونسترينت_فروم_جسون": "optlang.interface.Constraint.from_json",
    "وبتلانج_ينتيرفاك_كونسترينت_كلون": "optlang.interface.Constraint.clone",
    "وبتلانج_ينتيرفاك_كونفيجوراتيون": "optlang.interface.Configuration",
    "وبتلانج_ينتيرفاك_كونفيجوراتيون_كلون": "optlang.interface.Configuration.clone",
    "وبتلانج_ينتيرفاك_ماثيماتيكال_بروجرامينج_كونفيجوراتيون": "optlang.interface.MathematicalProgrammingConfiguration",
    "وبتلانج_ينتيرفاك_موديل": "optlang.interface.Model",
    "وبتلانج_ينتيرفاك_موديل_أضف": "optlang.interface.Model.add",
    "وبتلانج_ينتيرفاك_موديل_إلى_جسون": "optlang.interface.Model.to_json",
    "وبتلانج_ينتيرفاك_موديل_احذف": "optlang.interface.Model.remove",
    "وبتلانج_ينتيرفاك_موديل_حدّث": "optlang.interface.Model.update",
    "وبتلانج_ينتيرفاك_موديل_فروم_جسون": "optlang.interface.Model.from_json",
    "وبتلانج_ينتيرفاك_موديل_كلون": "optlang.interface.Model.clone",
    "وبتلانج_ينتيرفاك_موديل_وبتيميز": "optlang.interface.Model.optimize",
    "وبتلانج_ينتيرفاك_وبتيميزاتيون_يكسبريسيون": "optlang.interface.OptimizationExpression",
    "وبتلانج_ينتيرفاك_وبتيميزاتيون_يكسبريسيون_جلب_لينير_كويفيسينتس": "optlang.interface.OptimizationExpression.get_linear_coefficients",
    "وبتلانج_ينتيرفاك_وبتيميزاتيون_يكسبريسيون_ضبط_لينير_كويفيسينتس": "optlang.interface.OptimizationExpression.set_linear_coefficients",
    "وبتلانج_ينتيرفاك_وبجيكتيف": "optlang.interface.Objective",
    "وبتلانج_ينتيرفاك_وبجيكتيف_إلى_جسون": "optlang.interface.Objective.to_json",
    "وبتلانج_ينتيرفاك_وبجيكتيف_ضبط_لينير_كويفيسينتس": "optlang.interface.Objective.set_linear_coefficients",
    "وبتلانج_ينتيرفاك_وبجيكتيف_فروم_جسون": "optlang.interface.Objective.from_json",
    "وبتلانج_ينتيرفاك_وبجيكتيف_كلون": "optlang.interface.Objective.clone",
    "وبتلانج_ينتيرفاك_يفولوتيوناري_وبتيميزاتيون_كونفيجوراتيون": "optlang.interface.EvolutionaryOptimizationConfiguration",
}

OPTLANG_CONSTS = {
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_GLP_SF_AUTO": "optlang.glpk_exact_interface.GLP_SF_AUTO",
    "وبتلانج_جلبك_يكساكت_ينتيرفاك_GLP_يتمليم": "optlang.glpk_exact_interface.GLP_ETMLIM",
    "وبتلانج_جلبك_ينتيرفاك_GLP_BV": "optlang.glpk_interface.GLP_BV",
    "وبتلانج_جلبك_ينتيرفاك_GLP_CV": "optlang.glpk_interface.GLP_CV",
    "وبتلانج_جلبك_ينتيرفاك_GLP_DB": "optlang.glpk_interface.GLP_DB",
    "وبتلانج_جلبك_ينتيرفاك_GLP_FEAS": "optlang.glpk_interface.GLP_FEAS",
    "وبتلانج_جلبك_ينتيرفاك_GLP_FR": "optlang.glpk_interface.GLP_FR",
    "وبتلانج_جلبك_ينتيرفاك_GLP_FX": "optlang.glpk_interface.GLP_FX",
    "وبتلانج_جلبك_ينتيرفاك_GLP_IV": "optlang.glpk_interface.GLP_IV",
    "وبتلانج_جلبك_ينتيرفاك_GLP_LO": "optlang.glpk_interface.GLP_LO",
    "وبتلانج_جلبك_ينتيرفاك_GLP_MAX": "optlang.glpk_interface.GLP_MAX",
    "وبتلانج_جلبك_ينتيرفاك_GLP_MIN": "optlang.glpk_interface.GLP_MIN",
    "وبتلانج_جلبك_ينتيرفاك_GLP_MSG_ALL": "optlang.glpk_interface.GLP_MSG_ALL",
    "وبتلانج_جلبك_ينتيرفاك_GLP_MSG_ERR": "optlang.glpk_interface.GLP_MSG_ERR",
    "وبتلانج_جلبك_ينتيرفاك_GLP_MSG_OFF": "optlang.glpk_interface.GLP_MSG_OFF",
    "وبتلانج_جلبك_ينتيرفاك_GLP_MSG_ON": "optlang.glpk_interface.GLP_MSG_ON",
    "وبتلانج_جلبك_ينتيرفاك_GLP_OFF": "optlang.glpk_interface.GLP_OFF",
    "وبتلانج_جلبك_ينتيرفاك_GLP_ON": "optlang.glpk_interface.GLP_ON",
    "وبتلانج_جلبك_ينتيرفاك_GLP_OPT": "optlang.glpk_interface.GLP_OPT",
    "وبتلانج_جلبك_ينتيرفاك_GLP_SF_AUTO": "optlang.glpk_interface.GLP_SF_AUTO",
    "وبتلانج_جلبك_ينتيرفاك_GLP_UNBND": "optlang.glpk_interface.GLP_UNBND",
    "وبتلانج_جلبك_ينتيرفاك_GLP_UNDEF": "optlang.glpk_interface.GLP_UNDEF",
    "وبتلانج_جلبك_ينتيرفاك_GLP_UP": "optlang.glpk_interface.GLP_UP",
    "وبتلانج_جلبك_ينتيرفاك_GLP_نوفيس": "optlang.glpk_interface.GLP_NOFEAS",
    "وبتلانج_جلبك_ينتيرفاك_GLP_يتمليم": "optlang.glpk_interface.GLP_ETMLIM",
    "وبتلانج_جلبك_ينتيرفاك_GLP_ينفيس": "optlang.glpk_interface.GLP_INFEAS",
    "وبتلانج_سيمبوليكس_USE_سيمينجين": "optlang.symbolics.USE_SYMENGINE",
    "وبتلانج_سيمبوليكس_سيمينجين_بريفيرينك": "optlang.symbolics.SYMENGINE_PREFERENCE",
    "وبتلانج_ينتيرفاك_NODE_LIMIT": "optlang.interface.NODE_LIMIT",
    "وبتلانج_ينتيرفاك_TIME_LIMIT": "optlang.interface.TIME_LIMIT",
    "وبتلانج_ينتيرفاك_ابورتيد": "optlang.interface.ABORTED",
    "وبتلانج_ينتيرفاك_سبيسيال": "optlang.interface.SPECIAL",
    "وبتلانج_ينتيرفاك_سوبوبتيمال": "optlang.interface.SUBOPTIMAL",
    "وبتلانج_ينتيرفاك_سولوتيون_LIMIT": "optlang.interface.SOLUTION_LIMIT",
    "وبتلانج_ينتيرفاك_فيسيبل": "optlang.interface.FEASIBLE",
    "وبتلانج_ينتيرفاك_كوتوف": "optlang.interface.CUTOFF",
    "وبتلانج_ينتيرفاك_لوديد": "optlang.interface.LOADED",
    "وبتلانج_ينتيرفاك_ميموري_LIMIT": "optlang.interface.MEMORY_LIMIT",
    "وبتلانج_ينتيرفاك_نوفيسيبل": "optlang.interface.NOFEASIBLE",
    "وبتلانج_ينتيرفاك_نوميريك": "optlang.interface.NUMERIC",
    "وبتلانج_ينتيرفاك_وبتيمال": "optlang.interface.OPTIMAL",
    "وبتلانج_ينتيرفاك_ونباونديد": "optlang.interface.UNBOUNDED",
    "وبتلانج_ينتيرفاك_ونديفينيد": "optlang.interface.UNDEFINED",
    "وبتلانج_ينتيرفاك_يتيراتيون_LIMIT": "optlang.interface.ITERATION_LIMIT",
    "وبتلانج_ينتيرفاك_ينبروجريس": "optlang.interface.INPROGRESS",
    "وبتلانج_ينتيرفاك_ينتيروبتيد": "optlang.interface.INTERRUPTED",
    "وبتلانج_ينتيرفاك_ينفيسيبل": "optlang.interface.INFEASIBLE",
    "وبتلانج_ينتيرفاك_ينفيسيبل_OR_ونباونديد": "optlang.interface.INFEASIBLE_OR_UNBOUNDED",
}

IMPORT_MODULES = ['optlang', 'optlang.container', 'optlang.duality', 'optlang.exceptions', 'optlang.expression_parsing', 'optlang.glpk_exact_interface', 'optlang.glpk_interface', 'optlang.interface', 'optlang.matrix_interface', 'optlang.scipy_interface', 'optlang.symbolics', 'optlang.util']
IMPORT_CHECK = r"(?<![\w.])(?:optlang)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPTLANG_HELP = [
    "# optlang - مكتبة optlang للغة APL",
]

_OPTLANG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _optlang_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPTLANG_CONSTS:
        return OPTLANG_CONSTS[word]
    if word in OPTLANG_FUNCS:
        return OPTLANG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPTLANG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPTLANG_TOKEN.sub(_optlang_replace, text)
