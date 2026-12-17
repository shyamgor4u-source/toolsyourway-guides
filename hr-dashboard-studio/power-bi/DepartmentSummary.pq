// Optional alternative to Get data > Excel. Replace FilePath, then paste into a new blank query's Advanced Editor.
let
    FilePath = "C:\\YourFolder\\BI-Import.xlsx",
    Source = Excel.Workbook(File.Contents(FilePath), null, true),
    Summary = Source{[Item="DepartmentSummary", Kind="Table"]}[Data],
    Typed = Table.TransformColumnTypes(Summary, {
        {"ReportingDate", type date}, {"Department", type text},
        {"Headcount", Int64.Type}, {"Active", Int64.Type}, {"OnLeave", Int64.Type},
        {"Onboarding", Int64.Type}, {"NewHires", Int64.Type}, {"CompliantEmployees", Int64.Type},
        {"TrainingAssigned", Int64.Type}, {"TrainingCompleted", Int64.Type},
        {"PTOBalanceDaysTotal", type number}, {"ContractsDue", Int64.Type},
        {"Present", Int64.Type}, {"Eligible", Int64.Type}
    })
in
    Typed
