# Domain metadata loaded by frappe.get_domain_data("Agriculture").
# Every Agriculture DocType is restrict_to_domain = "Agriculture", so enabling
# the domain imports agriculture.agriculture.agriculture.data.

data = {
	"restricted_roles": [
		"Agriculture Manager",
		"Agriculture User",
	],
	"modules": ["Agriculture"],
	"on_setup": "agriculture.agriculture.setup.setup_agriculture",
}
