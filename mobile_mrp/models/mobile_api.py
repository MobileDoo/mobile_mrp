from odoo import _, api, models


class MobileApi(models.AbstractModel):
    _inherit = 'mobile.api'

    @api.model
    def _mobile_features(self):
        return super()._mobile_features() + ['workorders']

    @api.model
    def _mobile_record_services(self):
        return dict(super()._mobile_record_services(), workorders='mobile.workorder.service')

    @api.model
    def _mobile_access(self):
        access = super()._mobile_access()
        if self.env.user.has_group('mrp.group_mrp_user') and self.env['mrp.workorder'].check_access_rights('read', raise_exception=False):
            access['workorders'] = {'view': True}
        return access

    @api.model
    def _mobile_home_tiles(self):
        return super()._mobile_home_tiles() + [
            {'key': 'workorders', 'label': _('Work orders'), 'feature': 'workorders', 'capability': 'view', 'sequence': 30},
        ]

    @api.model
    def _mobile_home_tabs(self):
        return super()._mobile_home_tabs() + [
            {'key': 'workorders', 'label': _('Work orders'), 'feature': 'workorders', 'capability': 'view', 'sequence': 25},
        ]
