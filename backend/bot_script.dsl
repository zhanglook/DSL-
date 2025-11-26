SCENE Start
    SAY "您好！我是智能客服。请问有什么可以帮您？（您可以说：我要报修，或者查询订单）"
    IF_INTENT Report_Fault GOTO Ask_Model
    IF_INTENT Check_Order GOTO Track_Order

SCENE Ask_Model
    SAY "收到，请告诉我您产品的具体型号。"
    IF_INTENT Provide_Info GOTO Confirm_Repair

SCENE Confirm_Repair
    SAY "好的，型号已记录。维修师傅会在24小时内联系您。还有什么需要帮忙的吗？"
    IF_INTENT Quit GOTO End
    IF_INTENT Report_Fault GOTO Ask_Model

SCENE Track_Order
    SAY "请提供您的手机号或订单号。"
    IF_INTENT Provide_Info GOTO Show_Status

SCENE Show_Status
    SAY "您的订单正在配送中，预计明天送达。"
    IF_INTENT Quit GOTO End

SCENE End
    SAY "感谢您的咨询，再见！"