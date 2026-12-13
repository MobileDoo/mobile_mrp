"""Work orders on the shop floor: what is to do, and start / pause / done from the phone.

Odoo Community has no start and stop on the form of a work order: they are the buttons of the work order lines of the
manufacturing order (and of the tablet view of Enterprise). The app gets them here, and they run Odoo's own methods
(`button_start`, `button_pending`, `button_finish`): time tracking, the state of the manufacturing order and the
next work orders follow as on the web.
"""
from odoo import _, api, models

START, PAUSE, FINISH = 'workorder_start', 'workorder_pause', 'workorder_finish'
CLOSED = ('done', 'cancel')
ORDER_CLOSED = ('draft', 'done', 'cancel')


class MobileWorkorderService(models.AbstractModel):
    _name = 'mobile.workorder.service'
    _inherit = 'mobile.record.service'
    _description = 'Mobile Work Order Service'

    _mobile_model = 'mrp.workorder'
    _mobile_feature = 'workorders'
    _mobile_create_capability = None
    _mobile_scope_capabilities = {'todo': 'view', 'mine': 'view'}
    # Missing ones (other Odoo versions) are skipped.
    _mobile_core_field_names = [
        'production_id', 'product_id', 'workcenter_id', 'qty_production', 'qty_remaining', 'product_uom_id',
        'duration_expected', 'duration', 'date_start', 'state',
    ]
    _mobile_list_field_names = [
        'name', 'production_id', 'product_id', 'workcenter_id', 'qty_production', 'qty_remaining', 'product_uom_id',
        'duration_expected', 'duration', 'date_start', 'state', 'is_user_working',
    ]

    @api.model
    def _mine(self):
        """Work orders the user is timing right now (an open time line of theirs)."""
        return self.env['mrp.workcenter.productivity'].search([
            ('user_id', '=', self.env.uid), ('date_end', '=', False), ('workorder_id', '!=', False),
        ]).workorder_id

    @api.model
    def _mobile_domain(self, scope, params):
        open_orders = [('state', 'not in', CLOSED), ('production_id.state', 'not in', ORDER_CLOSED)]
        if scope == 'todo':
            return open_orders
        if scope == 'mine':
            return open_orders + [('id', 'in', self._mine().ids)]
        return super()._mobile_domain(scope, params)

    @api.model
    def _mobile_search_domain(self, query):
        return ['|', '|', '|', ('name', 'ilike', query), ('production_id', 'ilike', query),
                ('product_id', 'ilike', query), ('workcenter_id', 'ilike', query)]

    @api.model
    def _mobile_order(self, scope):
        return 'date_start asc, id asc' if 'date_start' in self.env['mrp.workorder']._fields else 'id asc'

    @api.model
    def _button(self, name, label, style):
        return {'key': f'mobile:{name}', 'type': 'mobile', 'name': name, 'label': label, 'style': style, 'confirm': False}

    @api.model
    def _mobile_buttons(self, record, buttons):
        """Start, pause and done in place of the form's buttons (its wizards are made for a desk)."""
        if record.state in CLOSED or record.production_id.state in ORDER_CLOSED:
            return []
        working = record.is_user_working
        result = [self._button(PAUSE, _('Pause'), 'secondary') if working else self._button(START, _('Start'), 'primary')]
        if working or record.state == 'progress':
            # One main button: "Done" while the user works on it, "Start" otherwise.
            result.append(self._button(FINISH, _('Done'), 'primary' if working else 'secondary'))
        return result

    @api.model
    def _mobile_run_button(self, record, name):
        if name == START:
            return record.button_start()
        if name == PAUSE:
            return record.button_pending()
        if name == FINISH:
            return record.button_finish()
        return super()._mobile_run_button(record, name)
