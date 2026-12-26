from django_otp.admin import OTPAdminSite


class GobezAdminSite(OTPAdminSite):
    site_header = "Gobez administration"
    site_title = "Gobez admin"
    index_title = "Gobez administration"


admin_site = GobezAdminSite(name="gobez_admin")
