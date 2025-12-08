from caainp_csm.plan_csm import PlanState
from caainp_cvm.nav_engine import init_plan, compute_nav_output, _get_csv_path

CSV_PATH = _get_csv_path()

# 네비게이션 시작
def start_navigation(user_text: str, start_room: int, image_path: str):
    plan, _ = init_plan(
        user_text=user_text,
        start_room=start_room,
    )
    
    out = compute_nav_output(
        image_path=str(image_path),
        plan=plan,
        prev_node=None,
        csv_path=str(CSV_PATH),
    )

    nav_output = out["nav_output"]
    plan = out["plan"]
    prev_node = nav_output["current_node"]
    
    return plan, nav_output, prev_node

# 쿠키 값에 저장된 plan, prev_node이 있다면 compute_nav_output 함수를 통해 네비게이션 결과를 반환
def navigation_step(plan, prev_node, image_path: str):
    out = compute_nav_output(
        image_path=str(image_path),
        plan=plan,
        prev_node=prev_node,
        csv_path=str(CSV_PATH),
    )

    nav_output = out["nav_output"]
    plan = out["plan"]
    prev_node = nav_output["current_node"]
    
    return plan, nav_output, prev_node