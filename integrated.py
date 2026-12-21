"""End-to-end preliminary quantity, procurement and payment workflow."""
from takeoff import estimate_drawing
from inventory import material_plan
from field_payment import field_payment
def run_project(nodes,edges,catalog,node_codes,cable_codes,stock,measurements,period,allowance_percent=0,vat=0,deduction=0):
    estimate=estimate_drawing(nodes,edges,catalog,node_codes,cable_codes,allowance_percent)
    procurement=material_plan(estimate,stock)
    payment=field_payment(estimate,measurements,period,vat,deduction)
    return dict(estimate=estimate,procurement=procurement,payment=payment)
