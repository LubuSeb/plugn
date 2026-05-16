from pathlib import Path


plan_controller = Path("backend/controllers/PlanController.php")
source = plan_controller.read_text()

if "public function actionUpdatePrice($id)" not in source:
    raise SystemExit("actionUpdatePrice was not found")

action_body = source.split("public function actionUpdatePrice($id)", 1)[1]
action_body = action_body.split("public function actionDelete($id)", 1)[0]

if "PlanPrice::deleteAll();" in action_body:
    raise SystemExit("actionUpdatePrice still deletes all plan prices")

scoped_delete = "PlanPrice::deleteAll(['plan_id' => $model->plan_id]);"
if scoped_delete not in action_body:
    raise SystemExit("actionUpdatePrice does not scope plan price deletion to the selected plan")

if "Yii::$app->db->transaction(function () use ($model, $data)" not in action_body:
    raise SystemExit("plan price regeneration is not wrapped in a transaction")

if "batchInsert('plan_price'" not in action_body:
    raise SystemExit("plan price batch insert is missing")

print("Plan price update scope check passed.")
