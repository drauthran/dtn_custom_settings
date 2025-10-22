/** @odoo-module */

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class MainApp extends Component {
    static template = "dtn_custom_settings.MainApp";

    setup() {
        // Використовуємо сервіс 'orm'
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            isFeatureEnabled: false,
        });

        onWillStart(async () => {

            const param = await this.orm.call(
                "ir.config_parameter", // Назва моделі
                "get_param",             // Назва методу
                ["dtn_custom_settings.dtn_my_custom_boolean"], // args
                { default: "False" }     // kwargs
            );
            this.state.isFeatureEnabled = (param === "True");
        });
    }

    onSettingsClick() {
        this.action.doAction("dtn_custom_settings.dtn_custom_settings_action");
    }
}

registry.category("actions").add("dtn_custom_settings.main_app_action", MainApp);