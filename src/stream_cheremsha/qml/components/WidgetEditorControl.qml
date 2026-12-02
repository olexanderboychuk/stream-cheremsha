pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import components

ColumnLayout {
    id: root
    property string label: ""
    property string description: ""
    property string type: "text"
    property string field: ""
    property var value: ""
    property var options: []
    property var optionLabels: []
    property real minimum: 0
    property real maximum: 100
    property bool wide: false
    signal changed(string field, var value)

    component PlatField: TextField {
        implicitHeight: 36
        color: ConnTheme.ink
        font.pixelSize: 13
        padding: 9
        hoverEnabled: true
        selectByMouse: true
        background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: parent.activeFocus ? ConnTheme.focusRing : (parent.hovered ? ConnTheme.cardTop : ConnTheme.cardEdge); Behavior on border.color { ColorAnimation { duration: 160 } } }
    }
    component IconBtn: Rectangle {
        property string iconName: ""
        property bool disabled: false
        signal clicked()
        implicitWidth: 36
        implicitHeight: 36
        radius: ConnTheme.buttonRadius
        opacity: disabled ? 0.35 : 1.0
        color: btnArea.pressed ? ConnTheme.cardBase : (btnArea.containsMouse && !disabled ? ConnTheme.cardEdge : ConnTheme.raised)
        border.width: 1
        border.color: btnArea.containsMouse && !disabled ? ConnTheme.cardTop : ConnTheme.cardEdge
        Behavior on color { ColorAnimation { duration: 160 } }
        Behavior on border.color { ColorAnimation { duration: 160 } }
        Image {
            anchors.centerIn: parent
            width: ConnTheme.iconPx; height: ConnTheme.iconPx
            fillMode: Image.PreserveAspectFit
            source: iconName ? Qt.resolvedUrl("../../assets/icons/" + iconName) : ""
        }
        MouseArea { id: btnArea; anchors.fill: parent; hoverEnabled: true; cursorShape: Qt.PointingHandCursor; enabled: !parent.disabled; onClicked: parent.clicked() }
    }

    Layout.fillWidth: true
    spacing: 8

    RowLayout {
        visible: root.type !== "social_platforms" && root.type !== "leaderboard_sequence"
        Layout.fillWidth: true
        spacing: 12
        ColumnLayout {
            Layout.fillWidth: true
            Layout.minimumWidth: 0
            spacing: 4
            Text { text: root.label; color: ConnTheme.ink; font.pixelSize: 12; font.weight: Font.Medium }
            Text {
                visible: root.description !== ""
                text: root.description
                color: ConnTheme.muted
                font.pixelSize: 10
                wrapMode: Text.WordWrap
                Layout.fillWidth: true
            }
        }

        TextField {
            id: textField
            visible: root.type === "text" || root.type === "url" || root.type === "hotkey"
            Layout.preferredWidth: 150
            Layout.minimumWidth: 150
            Layout.maximumWidth: 150
            implicitHeight: 36
            text: root.value
            color: ConnTheme.ink
            padding: 9
            hoverEnabled: true
            placeholderText: root.type === "url" ? "https://" : "Введіть значення"
            background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: textField.activeFocus ? ConnTheme.focusRing : (textField.hovered ? ConnTheme.cardTop : ConnTheme.cardEdge); Behavior on border.color { ColorAnimation { duration: 160 } } }
            onTextChanged: if (activeFocus) root.changed(root.field, text)
        }
        SpinBox {
            id: spinBox
            visible: root.type === "number"
            Layout.preferredWidth: 124
            Layout.minimumWidth: 124
            Layout.maximumWidth: 124
            from: root.minimum; to: root.maximum
            value: Number(root.value === undefined || root.value === null || root.value === "" ? root.minimum : root.value)
             function stepBy(delta) {
                 value = Math.max(from, Math.min(to, value + delta * stepSize));
                 root.changed(root.field, value);
             }
            editable: true
            implicitHeight: 36
            font.pixelSize: 13
            contentItem: TextInput { text: spinBox.displayText; color: ConnTheme.ink; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter; readOnly: !spinBox.editable }
            background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: spinBox.activeFocus ? ConnTheme.focusRing : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
            down.indicator: Item {
                implicitWidth: 30; implicitHeight: 36
                anchors.left: parent.left; anchors.verticalCenter: parent.verticalCenter
                Rectangle { anchors.fill: parent; radius: ConnTheme.fieldRadius; color: spinDown.pressed ? ConnTheme.cardBase : (spinDown.containsMouse ? ConnTheme.cardEdge : ConnTheme.fieldBg); border.color: spinDown.containsMouse ? ConnTheme.cardTop : ConnTheme.cardEdge; border.width: 1 }
                Image { anchors.centerIn: parent; width: ConnTheme.iconPx; height: ConnTheme.iconPx; fillMode: Image.PreserveAspectFit; source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg") }
                MouseArea { id: spinDown; anchors.fill: parent; hoverEnabled: true; cursorShape: Qt.PointingHandCursor; onClicked: spinBox.stepBy(-1) }
            }
            up.indicator: Item {
                implicitWidth: 30; implicitHeight: 36
                anchors.right: parent.right; anchors.verticalCenter: parent.verticalCenter
                Rectangle { anchors.fill: parent; radius: ConnTheme.fieldRadius; color: spinUp.pressed ? ConnTheme.cardBase : (spinUp.containsMouse ? ConnTheme.cardEdge : ConnTheme.fieldBg); border.color: spinUp.containsMouse ? ConnTheme.cardTop : ConnTheme.cardEdge; border.width: 1 }
                Image { anchors.centerIn: parent; width: ConnTheme.iconPx; height: ConnTheme.iconPx; fillMode: Image.PreserveAspectFit; source: Qt.resolvedUrl("../../assets/icons/chevron-up.svg") }
                MouseArea { id: spinUp; anchors.fill: parent; hoverEnabled: true; cursorShape: Qt.PointingHandCursor; onClicked: spinBox.stepBy(1) }
            }
            onValueModified: root.changed(root.field, value)
        }
        Slider {
            visible: root.type === "slider"
            Layout.preferredWidth: 150
            Layout.minimumWidth: 150
            Layout.maximumWidth: 150
            from: root.minimum; to: root.maximum
            value: Number(root.value === undefined || root.value === null || root.value === "" ? root.minimum : root.value)
            onMoved: root.changed(root.field, value)
        }
        CheremshaSwitch {
            visible: root.type === "toggle" || root.type === "checkbox"
            id: switchControl
            Layout.preferredWidth: ConnTheme.switchW
            Layout.minimumWidth: ConnTheme.switchW
            Layout.maximumWidth: ConnTheme.switchW
            checked: root.value === true || root.value === "true" || root.value === "1"
            onClicked: root.changed(root.field, checked)
        }
        ComboBox {
            id: comboBox
            visible: root.type === "select" || root.type === "dropdown"
            Layout.preferredWidth: 140
            Layout.minimumWidth: 140
            Layout.maximumWidth: 140
            model: root.optionLabels.length ? root.optionLabels : root.options
            currentIndex: Math.max(0, root.options.indexOf(root.value))
            hoverEnabled: true
            implicitHeight: 36
            contentItem: Text { text: comboBox.displayText; color: ConnTheme.ink; font.pixelSize: 13; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
            background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.base; border.width: 1; border.color: comboBox.hovered ? ConnTheme.cardEdge : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
            indicator: Image { x: comboBox.width - width - 12; y: (comboBox.height - height) / 2; source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg"); width: ConnTheme.iconPx; height: ConnTheme.iconPx; fillMode: Image.PreserveAspectFit; color: comboBox.popup.visible ? ConnTheme.ink2 : ConnTheme.muted; font.pixelSize: 14 }
            delegate: ItemDelegate {
                id: comboDelegate
                required property int index
                width: comboBox.width - 8
                implicitHeight: 35
                highlighted: comboBox.currentIndex === index
                hoverEnabled: true
                contentItem: Text { text: comboBox.textAt(comboDelegate.index); color: ConnTheme.ink; font.pixelSize: 12; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                background: Rectangle { radius: ConnTheme.buttonRadius; color: comboDelegate.highlighted ? "#2b292760" : (comboDelegate.hovered ? ConnTheme.cardEdge : "transparent"); border.width: comboDelegate.highlighted ? 1 : 0; border.color: ConnTheme.cardTop; Behavior on color { ColorAnimation { duration: 150 } } }
            }
            popup: Popup {
                y: comboBox.height + 4
                width: comboBox.width
                padding: 4
                implicitHeight: Math.min(240, contentItem.implicitHeight + 8)
                contentItem: ListView {
                    clip: true
                    implicitHeight: contentHeight
                    model: comboBox.popup.visible ? comboBox.delegateModel : null
                    currentIndex: comboBox.highlightedIndex
                    ScrollIndicator.vertical: ScrollIndicator { width: 5 }
                }
                background: Rectangle {
                    radius: ConnTheme.cardRadius
                    color: ConnTheme.cardBase
                    border.width: 1
                    border.color: ConnTheme.cardEdge
                    Rectangle { anchors.fill: parent; anchors.margins: 3; color: "transparent"; border.width: 1; border.color: ConnTheme.base; opacity: 0.35; radius: ConnTheme.buttonRadius; z: -1 }
                }
            }
            onActivated: root.changed(root.field, root.options[currentIndex])
        }
        CheremshaFontPicker {
            visible: root.type === "font"
            fontFamily: String(root.value === undefined || root.value === null ? "" : root.value)
            onFontPicked: function(family) { root.changed(root.field, family) }
        }
        CheremshaColorPicker {
            visible: root.type === "color"
            Layout.preferredWidth: 300
            Layout.minimumWidth: 280
            Layout.maximumWidth: 340
            Layout.fillWidth: true
            value: String(root.value === undefined || root.value === null ? "#000000" : root.value)
            onAccepted: function(colorValue) { root.changed(root.field, colorValue) }
        }
        Button {
            id: utilityButton
            visible: ["list", "repeater", "draggable", "file", "image", "button"].indexOf(root.type) >= 0
            text: root.type === "button" ? root.label : "Налаштувати"
            hoverEnabled: true
            implicitHeight: 36
            Layout.preferredWidth: 120
            Layout.minimumWidth: 120
            leftPadding: 12; rightPadding: 12
            contentItem: Text { text: utilityButton.text; color: ConnTheme.ink; font.pixelSize: 12; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
            background: Rectangle { radius: ConnTheme.cardRadius; color: utilityButton.pressed ? ConnTheme.cardEdge : (utilityButton.hovered ? ConnTheme.cardEdge : ConnTheme.cardBase); border.width: 1; border.color: utilityButton.hovered ? ConnTheme.cardEdge : ConnTheme.cardEdge; Behavior on color { ColorAnimation { duration: 160 } } }
            onClicked: {
                if (root.type === "list") {
                    try { listEditor.text = JSON.stringify(root.value || [], null, 2) } catch (e) { listEditor.text = "[]" }
                    listPopup.open()
                } else {
                    root.changed(root.field, root.value)
                }
            }
        }
    }

    ColumnLayout {
        id: platEditor
        visible: root.type === "social_platforms"
        Layout.fillWidth: true
        spacing: 8
        property var platformOptions: root.options && root.options.length ? root.options : ["twitch", "youtube", "kick", "telegram", "tiktok", "instagram", "discord", "x", "facebook"]
        property var entries: []
        function syncFromValue() {
            var v = root.value;
            if (typeof v === "string") {
                try { v = JSON.parse(v); } catch (e) { v = []; }
            } else if (v !== null && typeof v === "object" && !Array.isArray(v)) {
                // QVariantList from the Python bridge is array-like but fails
                // Array.isArray; normalize via JSON roundtrip instead of wiping.
                try { v = JSON.parse(JSON.stringify(v)); } catch (e) { v = []; }
            }
            if (!Array.isArray(v)) v = [];
            var out = [];
            for (var i = 0; i < v.length; ++i) {
                var r = v[i] || {};
                out.push({id: r.id || "", platform: String(r.platform || "twitch").toLowerCase(), username: String(r.username || ""), url: String(r.url || ""), enabled: r.enabled !== false, order: i});
            }
            entries = out;
        }
        Component.onCompleted: syncFromValue()
        onVisibleChanged: if (visible) syncFromValue()
        Connections { target: root; function onValueChanged() { platEditor.syncFromValue(); } }
        function commit(list) {
            var out = [];
            for (var i = 0; i < list.length; ++i) {
                var r = list[i] || {};
                out.push({id: r.id || "", platform: String(r.platform || "twitch").toLowerCase(), username: String(r.username || ""), url: String(r.url || ""), enabled: r.enabled !== false, order: i});
            }
            entries = JSON.parse(JSON.stringify(out));
            root.changed(root.field, out);
        }
        function currentList() { return entries; }
        function cloneList() { return JSON.parse(JSON.stringify(entries)); }
        Text {
            visible: platEditor.entries.length === 0
            text: "No platforms yet — pick one below and press + Add platform."
            color: ConnTheme.muted
            font.pixelSize: 11
            wrapMode: Text.WordWrap
            Layout.fillWidth: true
        }
        Repeater {
            model: platEditor.entries
            delegate: Rectangle {
                required property int index
                required property var modelData
                Layout.fillWidth: true
                implicitHeight: platCol.implicitHeight + 20
                radius: ConnTheme.panelRadius
                color: ConnTheme.cardBase
                border.width: 1
                border.color: ConnTheme.cardEdge
                ColumnLayout {
                    id: platCol
                    anchors.fill: parent
                    anchors.margins: 10
                    spacing: 8
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        Text {
                            text: String(index + 1).padStart(2, "0")
                            color: ConnTheme.ink2
                            font.pixelSize: 11
                            font.weight: Font.Medium
                            Layout.preferredWidth: 22
                        }
                        ComboBox {
                            id: platCombo
                            Layout.preferredWidth: 140
                            Layout.minimumWidth: 140
                            Layout.maximumWidth: 140
                            implicitHeight: 36
                            hoverEnabled: true
                            model: platEditor.platformOptions
                            currentIndex: Math.max(0, platEditor.platformOptions.indexOf(String(modelData.platform || "").toLowerCase()))
                            contentItem: Text { text: platCombo.displayText; color: ConnTheme.ink; font.pixelSize: 13; font.capitalization: Font.Capitalize; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                            background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.base; border.width: 1; border.color: platCombo.hovered ? ConnTheme.cardEdge : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
                            indicator: Image { x: platCombo.width - width - 12; y: (platCombo.height - height) / 2; source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg"); width: ConnTheme.iconPx; height: ConnTheme.iconPx; fillMode: Image.PreserveAspectFit; color: platCombo.popup.visible ? ConnTheme.ink2 : ConnTheme.muted; font.pixelSize: 14 }
                            delegate: ItemDelegate {
                                required property int index
                                width: platCombo.width - 8
                                implicitHeight: 35
                                highlighted: platCombo.currentIndex === index
                                hoverEnabled: true
                                contentItem: Text { text: platCombo.textAt(index); color: ConnTheme.ink; font.pixelSize: 12; font.capitalization: Font.Capitalize; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                                background: Rectangle { radius: ConnTheme.buttonRadius; color: highlighted ? "#2b292760" : (hovered ? ConnTheme.cardEdge : "transparent"); border.width: highlighted ? 1 : 0; border.color: ConnTheme.cardTop }
                            }
                            popup: Popup {
                                y: platCombo.height + 4
                                width: platCombo.width
                                padding: 4
                                implicitHeight: Math.min(240, contentItem.implicitHeight + 8)
                                contentItem: ListView {
                                    clip: true
                                    implicitHeight: contentHeight
                                    model: platCombo.popup.visible ? platCombo.delegateModel : null
                                    currentIndex: platCombo.highlightedIndex
                                    ScrollIndicator.vertical: ScrollIndicator { width: 5 }
                                }
                                background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.cardBase; border.width: 1; border.color: ConnTheme.cardEdge }
                            }
                            onActivated: function(idx) {
                                var list = platEditor.cloneList();
                                list[index].platform = platEditor.platformOptions[idx];
                                platEditor.commit(list);
                            }
                        }
                        PlatField {
                            Layout.fillWidth: true
                            placeholderText: "@username"
                            text: modelData.username || ""
                            onEditingFinished: {
                                var list = platEditor.cloneList();
                                list[index].username = text;
                                platEditor.commit(list);
                            }
                        }
                        CheremshaSwitch {
                            Layout.preferredWidth: ConnTheme.switchW
                            Layout.minimumWidth: ConnTheme.switchW
                            Layout.maximumWidth: ConnTheme.switchW
                            checked: modelData.enabled !== false
                            onClicked: {
                                var list = platEditor.cloneList();
                                list[index].enabled = checked;
                                platEditor.commit(list);
                            }
                        }
                    }
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        Item { Layout.preferredWidth: 22; Layout.minimumWidth: 22; Layout.maximumWidth: 22 }
                        PlatField {
                            Layout.fillWidth: true
                            placeholderText: "https://"
                            font.pixelSize: 12
                            text: modelData.url || ""
                            onEditingFinished: {
                                var list = platEditor.cloneList();
                                list[index].url = text;
                                platEditor.commit(list);
                            }
                        }
                        IconBtn { iconName: "chevron-up.svg"; disabled: index <= 0; onClicked: { var l = platEditor.cloneList(); var t = l[index-1]; l[index-1] = l[index]; l[index] = t; platEditor.commit(l); } }
                        IconBtn { iconName: "chevron-down.svg"; disabled: index >= platEditor.currentList().length - 1; onClicked: { var l = platEditor.cloneList(); var t = l[index+1]; l[index+1] = l[index]; l[index] = t; platEditor.commit(l); } }
                        IconBtn { iconName: "x.svg"; onClicked: { var l = platEditor.cloneList(); l.splice(index, 1); platEditor.commit(l); } }
                    }
                }
            }
        }
        Rectangle {
            Layout.fillWidth: true
            implicitHeight: addRow.implicitHeight + 20
            radius: ConnTheme.panelRadius
            color: "transparent"
            border.width: 1
            border.color: ConnTheme.cardEdge
            RowLayout {
                id: addRow
                anchors.fill: parent
                anchors.margins: 10
                spacing: 8
                Image { source: Qt.resolvedUrl("../../assets/icons/plus.svg"); width: ConnTheme.iconPx; height: ConnTheme.iconPx; fillMode: Image.PreserveAspectFit; Layout.alignment: Qt.AlignVCenter }
                ComboBox {
                    id: platAddBox
                    Layout.preferredWidth: 140
                    Layout.minimumWidth: 140
                    Layout.maximumWidth: 140
                    implicitHeight: 36
                    hoverEnabled: true
                    model: platEditor.platformOptions
                    contentItem: Text { text: platAddBox.displayText; color: ConnTheme.ink; font.pixelSize: 13; font.capitalization: Font.Capitalize; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                    background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: platAddBox.hovered ? ConnTheme.cardTop : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
                    indicator: Image {
                        x: platAddBox.width - width - 10
                        y: platAddBox.height / 2 - height / 2
                        width: ConnTheme.iconPx; height: ConnTheme.iconPx
                        fillMode: Image.PreserveAspectFit
                        source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg")
                        opacity: platAddBox.pressed ? 0.7 : 1.0
                    }
                    popup: Popup {
                        y: platAddBox.height + 4
                        width: platAddBox.width
                        padding: 4
                        contentItem: ListView {
                            clip: true
                            implicitHeight: Math.min(240, contentHeight)
                            model: platAddBox.popup.visible ? platAddBox.delegateModel : null
                            ScrollIndicator.vertical: ScrollIndicator { width: 5 }
                        }
                        background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.cardBase; border.width: 1; border.color: ConnTheme.cardEdge }
                    }
                }
                ConnPillButton {
                    Layout.fillWidth: true
                    primary: true
                    pillFontSize: 12
                    text: "Add platform"
                    onClicked: {
                        var list = platEditor.cloneList();
                        var v = platEditor.platformOptions[platAddBox.currentIndex] || "twitch";
                        list.push({id: "", platform: v, username: "", url: "", enabled: true, order: list.length});
                        platEditor.commit(list);
                    }
                }
            }
        }
    }

    ColumnLayout {
        id: seqEditor
        visible: root.type === "leaderboard_sequence"
        Layout.fillWidth: true
        spacing: 8
        property var sourceOptions: ["likers", "gifters", "sharers", "commenters", "contributors"]
        property var sourceLabels: ["Лайкери", "Донори", "Шери", "Коментатори", "Контриб'ютори"]
        property var sceneOptions: ["hall_of_fame", "arena", "energy_network"]
        property var sceneLabels: ["Зал слави", "Арена", "Енергомережа"]
        property var entries: []
        function syncFromValue() {
            var v = root.value;
            if (typeof v === "string") {
                try { v = JSON.parse(v); } catch (e) { v = []; }
            } else if (v !== null && typeof v === "object" && !Array.isArray(v)) {
                // QVariantList from the Python bridge is array-like but fails
                // Array.isArray; a JSON roundtrip normalizes it to a native array.
                // Without this the editor showed "empty" and the next save could
                // wipe a perfectly good stored rotation sequence.
                try { v = JSON.parse(JSON.stringify(v)); } catch (e) { v = []; }
            }
            if (!Array.isArray(v)) v = [];
            var out = [];
            for (var i = 0; i < v.length; ++i) {
                var r = v[i] || {};
                var src = String(r.source_id || r.source || "likers").toLowerCase();
                if (seqEditor.sourceOptions.indexOf(src) < 0) src = "likers";
                var scn = String(r.scene_id || r.scene || "hall_of_fame").toLowerCase();
                if (seqEditor.sceneOptions.indexOf(scn) < 0) scn = "hall_of_fame";
                var dur = Math.max(1, Math.min(120, Math.round(Number(r.duration_sec || r.duration || 8))));
                if (isNaN(dur)) dur = 8;
                out.push({source_id: src, scene_id: scn, duration_sec: dur});
            }
            entries = out;
        }
        Component.onCompleted: syncFromValue()
        onVisibleChanged: if (visible) syncFromValue()
        Connections { target: root; function onValueChanged() { seqEditor.syncFromValue(); } }
        function commit(list) {
            entries = JSON.parse(JSON.stringify(list));
            root.changed(root.field, JSON.parse(JSON.stringify(list)));
        }
        function cloneList() { return JSON.parse(JSON.stringify(entries)); }
        Text {
            text: root.label
            color: ConnTheme.ink
            font.pixelSize: 12
            font.weight: Font.Medium
            Layout.fillWidth: true
        }
        Text {
            visible: seqEditor.entries.length === 0
            text: "Порожньо — додайте крок нижче."
            color: ConnTheme.muted
            font.pixelSize: 11
            Layout.fillWidth: true
        }
        Repeater {
            model: seqEditor.entries
            delegate: Rectangle {
                required property int index
                required property var modelData
                Layout.fillWidth: true
                implicitHeight: seqRow.implicitHeight + 20
                radius: ConnTheme.panelRadius
                color: ConnTheme.cardBase
                border.width: 1
                border.color: ConnTheme.cardEdge
                ColumnLayout {
                    id: seqRow
                    anchors.fill: parent
                    anchors.margins: 10
                    spacing: 8
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        Text {
                            text: String(index + 1).padStart(2, "0")
                            color: ConnTheme.ink2
                            font.pixelSize: 11
                            font.weight: Font.Medium
                            Layout.preferredWidth: 22
                        }
                        ComboBox {
                            id: seqSourceBox
                            Layout.fillWidth: true
                            implicitHeight: 36
                            hoverEnabled: true
                            textRole: "text"
                            valueRole: "value"
                            model: ListModel {
                                ListElement { value: "likers"; text: "Лайкери" }
                                ListElement { value: "gifters"; text: "Донори" }
                                ListElement { value: "sharers"; text: "Шери" }
                                ListElement { value: "commenters"; text: "Коментатори" }
                                ListElement { value: "contributors"; text: "Контриб'ютори" }
                            }
                            currentIndex: Math.max(0, seqEditor.sourceOptions.indexOf(String(modelData.source_id || "likers")))
                            contentItem: Text { text: seqSourceBox.displayText; color: ConnTheme.ink; font.pixelSize: 13; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                            background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.base; border.width: 1; border.color: seqSourceBox.hovered ? ConnTheme.cardEdge : ConnTheme.cardEdge }
                            onActivated: function(idx) {
                                var list = seqEditor.cloneList();
                                list[index].source_id = seqEditor.sourceOptions[idx] || "likers";
                                seqEditor.commit(list);
                            }
                        }
                        ComboBox {
                            id: seqSceneBox
                            Layout.fillWidth: true
                            implicitHeight: 36
                            hoverEnabled: true
                            textRole: "text"
                            valueRole: "value"
                            model: ListModel {
                                ListElement { value: "hall_of_fame"; text: "Зал слави" }
                                ListElement { value: "arena"; text: "Арена" }
                                ListElement { value: "energy_network"; text: "Енергомережа" }
                            }
                            currentIndex: Math.max(0, seqEditor.sceneOptions.indexOf(String(modelData.scene_id || "hall_of_fame")))
                            contentItem: Text { text: seqSceneBox.displayText; color: ConnTheme.ink; font.pixelSize: 13; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                            background: Rectangle { radius: ConnTheme.cardRadius; color: ConnTheme.base; border.width: 1; border.color: seqSceneBox.hovered ? ConnTheme.cardEdge : ConnTheme.cardEdge }
                            onActivated: function(idx) {
                                var list = seqEditor.cloneList();
                                list[index].scene_id = seqEditor.sceneOptions[idx] || "hall_of_fame";
                                seqEditor.commit(list);
                            }
                        }
                    }
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        Text { text: "Тривалість (с)"; color: ConnTheme.muted; font.pixelSize: 11; Layout.fillWidth: true }
                        SpinBox {
                            from: 1; to: 120; stepSize: 1
                            value: Math.max(1, Math.min(120, Number(modelData.duration_sec || 8)))
                            editable: true
                            implicitHeight: 36
                            onValueModified: {
                                var list = seqEditor.cloneList();
                                list[index].duration_sec = value;
                                seqEditor.commit(list);
                            }
                        }
                        IconBtn { iconName: "chevron-up.svg"; disabled: index === 0; onClicked: {
                            var list = seqEditor.cloneList();
                            var tmp = list[index - 1]; list[index - 1] = list[index]; list[index] = tmp;
                            seqEditor.commit(list);
                        } }
                        IconBtn { iconName: "chevron-down.svg"; disabled: index >= seqEditor.entries.length - 1; onClicked: {
                            var list = seqEditor.cloneList();
                            var tmp = list[index + 1]; list[index + 1] = list[index]; list[index] = tmp;
                            seqEditor.commit(list);
                        } }
                        IconBtn { iconName: "x.svg"; disabled: seqEditor.entries.length <= 1; onClicked: {
                            var list = seqEditor.cloneList();
                            list.splice(index, 1);
                            seqEditor.commit(list);
                        } }
                    }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            spacing: 8
            ComboBox {
                id: seqAddSource
                Layout.fillWidth: true
                implicitHeight: 36
                hoverEnabled: true
                textRole: "text"
                valueRole: "value"
                model: ListModel {
                    ListElement { value: "likers"; text: "Лайкери" }
                    ListElement { value: "gifters"; text: "Донори" }
                    ListElement { value: "sharers"; text: "Шери" }
                    ListElement { value: "commenters"; text: "Коментатори" }
                    ListElement { value: "contributors"; text: "Контриб'ютори" }
                }
                contentItem: Text { text: seqAddSource.displayText; color: ConnTheme.ink; font.pixelSize: 13; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: seqAddSource.hovered ? ConnTheme.cardTop : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
                indicator: Image {
                    x: seqAddSource.width - width - 10
                    y: seqAddSource.height / 2 - height / 2
                    width: ConnTheme.iconPx; height: ConnTheme.iconPx
                    fillMode: Image.PreserveAspectFit
                    source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg")
                    opacity: seqAddSource.pressed ? 0.7 : 1.0
                }
            }
            ComboBox {
                id: seqAddScene
                Layout.fillWidth: true
                implicitHeight: 36
                hoverEnabled: true
                textRole: "text"
                valueRole: "value"
                model: ListModel {
                    ListElement { value: "hall_of_fame"; text: "Зал слави" }
                    ListElement { value: "arena"; text: "Арена" }
                    ListElement { value: "energy_network"; text: "Енергомережа" }
                }
                contentItem: Text { text: seqAddScene.displayText; color: ConnTheme.ink; font.pixelSize: 13; verticalAlignment: Text.AlignVCenter; leftPadding: 10; elide: Text.ElideRight }
                background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: seqAddScene.hovered ? ConnTheme.cardTop : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
                indicator: Image {
                    x: seqAddScene.width - width - 10
                    y: seqAddScene.height / 2 - height / 2
                    width: ConnTheme.iconPx; height: ConnTheme.iconPx
                    fillMode: Image.PreserveAspectFit
                    source: Qt.resolvedUrl("../../assets/icons/chevron-down.svg")
                    opacity: seqAddScene.pressed ? 0.7 : 1.0
                }
            }
            IconBtn { iconName: "plus.svg"; onClicked: {
                var list = seqEditor.cloneList();
                var src = seqAddSource.currentIndex >= 0 ? seqEditor.sourceOptions[seqAddSource.currentIndex] : "likers";
                var scn = seqAddScene.currentIndex >= 0 ? seqEditor.sceneOptions[seqAddScene.currentIndex] : "hall_of_fame";
                list.push({source_id: src || "likers", scene_id: scn || "hall_of_fame", duration_sec: 8});
                seqEditor.commit(list);
            } }
        }
    }

    Popup {
        id: listPopup
        parent: Overlay.overlay
        implicitWidth: Math.min(560, Math.max(360, root.width))
        implicitHeight: 360
        modal: true
        padding: 16
        background: Rectangle { radius: ConnTheme.panelRadius; color: ConnTheme.cardBase; border.width: 1; border.color: ConnTheme.cardEdge }
        contentItem: ColumnLayout {
            spacing: 10
            Text { text: root.label; color: ConnTheme.ink; font.pixelSize: 13; font.weight: Font.Medium }
            Text { text: "Edit the existing list entries without changing their stored schema."; color: ConnTheme.muted; font.pixelSize: 10; wrapMode: Text.WordWrap; Layout.fillWidth: true }
            TextArea {
                id: listEditor
                Layout.fillWidth: true
                Layout.fillHeight: true
                color: ConnTheme.ink
                font.family: "monospace"
                font.pixelSize: 11
                wrapMode: TextEdit.Wrap
                selectByMouse: true
                background: Rectangle { radius: ConnTheme.fieldRadius; color: ConnTheme.fieldBg; border.width: 1; border.color: listEditor.activeFocus ? ConnTheme.focusRing : ConnTheme.cardEdge; Behavior on border.color { ColorAnimation { duration: 160 } } }
            }
            RowLayout {
                Layout.fillWidth: true
                Item { Layout.fillWidth: true }
                ConnPillButton {
                    text: "Скасувати"
                    pillFontSize: 12
                    implicitHeight: ConnTheme.compactH
                    onClicked: listPopup.close()
                }
                ConnPillButton {
                    text: "Застосувати"
                    primary: true
                    pillFontSize: 12
                    implicitHeight: ConnTheme.compactH
                    onClicked: {
                        try {
                            var parsed = JSON.parse(listEditor.text)
                            if (!Array.isArray(parsed)) return
                            root.changed(root.field, parsed)
                            listPopup.close()
                        } catch (e) {}
                    }
                }
            }
        }
    }
}
