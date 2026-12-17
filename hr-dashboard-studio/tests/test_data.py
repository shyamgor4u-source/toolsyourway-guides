import sys,unittest,json,tempfile,csv,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from hr_data import validate,metrics,sample,build

class DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name);sample(cls.root)
        cls.data=json.loads((cls.root/'sample.json').read_text());cls.e=cls.data['employees'];cls.a=cls.data['attendance']
    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()
    def test_baseline(self):
        e,a=validate(self.e,self.a);m=metrics(e,a,'2026-12-17');self.assertEqual((m['headcount'],m['active'],m['onLeave'],m['newHires'],m['contractsDue']),(126,118,6,4,2));self.assertAlmostEqual(m['compliance'],119/126);self.assertAlmostEqual(m['trainingCompletion'],36/50);self.assertAlmostEqual(m['attendance'],480/504)
    def test_department(self):self.assertEqual(metrics(*validate(self.e,self.a),'2026-12-17','HR')['headcount'],25)
    def test_exact_snapshot(self):
        with self.assertRaises(ValueError):metrics(*validate(self.e,self.a),'2026-12-16')
    def test_duplicate(self):
        with self.assertRaises(ValueError):validate(self.e+[self.e[0]],self.a)
    def test_case_duplicate(self):
        extra=dict(self.e[0],EmployeeID='emp-001')
        with self.assertRaises(ValueError):validate(self.e+[extra],self.a)
    def test_missing_compliance(self):
        e=copy.deepcopy(self.e);e[0]['Compliant']=''
        with self.assertRaises(ValueError):validate(e,self.a)
    def test_numeric_zero_is_valid(self):
        e=copy.deepcopy(self.e);e[0]['TrainingAssigned']=0;e[0]['TrainingCompleted']=0;validate(e,self.a)
    def test_undefined_training(self):
        e=copy.deepcopy(self.e)
        for r in e:r.update(TrainingAssigned=0,TrainingCompleted=0)
        self.assertIsNone(metrics(*validate(e,self.a),'2026-12-17')['trainingCompletion'])
    def test_invalid_attendance(self):
        a=copy.deepcopy(self.a);a[0]['Present']=999
        with self.assertRaises(ValueError):validate(self.e,a)
    def test_duplicate_attendance(self):
        with self.assertRaises(ValueError):validate(self.e,self.a+[self.a[0]])
    def test_training_over_assignment(self):
        e=copy.deepcopy(self.e);e[0]['TrainingCompleted']=99
        with self.assertRaises(ValueError):validate(e,self.a)
    def test_future_hire(self):
        e=copy.deepcopy(self.e);e[0]['HireDate']='2027-01-01'
        with self.assertRaises(ValueError):validate(e,self.a)
    def test_spreadsheet_formula_identifier(self):
        e=copy.deepcopy(self.e);e[0]['EmployeeID']='=HYPERLINK("bad")'
        with self.assertRaises(ValueError):validate(e,self.a)
    def test_nan_rejected(self):
        e=copy.deepcopy(self.e);e[0]['PTOBalanceDays']='NaN'
        with self.assertRaises(ValueError):validate(e,self.a)
    def test_contract_boundary(self):
        e=copy.deepcopy(self.e)
        for r in e:r['ContractDueDate']=''
        for r in e:
            if r['SnapshotDate']=='2026-12-17' and r['EmployeeID']=='EMP-001':r['ContractDueDate']='2027-01-16'
        self.assertEqual(metrics(*validate(e,self.a),'2026-12-17')['contractsDue'],1)
    def test_no_attendance_is_unavailable(self):self.assertIsNone(metrics(*validate(self.e,[]),'2026-12-17')['attendance'])
    def test_export_reconciles(self):
        out=self.root/'built';build(self.root/'employees.csv',self.root/'attendance.csv','2026-12-17',out)
        rows=json.loads((out/'department_summary.json').read_text());self.assertEqual(sum(r['Headcount'] for r in rows),126);self.assertEqual(sum(r['CompliantEmployees'] for r in rows),119);self.assertEqual(sum(r['Present'] for r in rows),480);self.assertEqual(sum(r['Eligible'] for r in rows),504)
    def test_scoped_export(self):
        out=self.root/'hr-only';build(self.root/'employees.csv',self.root/'attendance.csv','2026-12-17',out,'HR');rows=json.loads((out/'department_summary.json').read_text());self.assertEqual([r['Department'] for r in rows],['HR']);self.assertEqual(rows[0]['Headcount'],25)
    def test_weighted_rate(self):
        out=self.root/'weighted';build(self.root/'employees.csv',self.root/'attendance.csv','2026-12-17',out);r=json.loads((out/'department_summary.json').read_text());rate=sum(x['CompliantEmployees'] for x in r)/sum(x['Headcount'] for x in r);self.assertAlmostEqual(rate,119/126);self.assertNotAlmostEqual(rate,sum(x['CompliantEmployees']/x['Headcount'] for x in r)/len(r))

if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(DataTests);result=unittest.TextTestRunner(verbosity=2).run(suite)
    (Path(__file__).parent/'data-results.json').write_text(json.dumps({'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'passed':result.wasSuccessful()},indent=2))
    sys.exit(not result.wasSuccessful())
