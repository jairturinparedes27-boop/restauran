"""El formulario de clientes rechaza documentos y teléfonos mal formados."""
from PyQt6 import QtWidgets


def _llenar(panel, doc, tel):
    ui = panel.ui
    ui.txtDocumentoCli.setText(doc)
    ui.txtNombreCli.setText("Cliente de prueba")
    ui.txtTelefonoCli.setText(tel)
    ui.txtDireccionCli.setText("Calle 1")


def test_cliente_con_dni_incompleto_no_se_guarda(panel, bd, monkeypatch):
    avisos = []
    monkeypatch.setattr(QtWidgets.QMessageBox, "warning", staticmethod(lambda *a, **k: avisos.append(a[1])))
    _llenar(panel, "1234", "987111222")
    panel.gestion_clientes.guardar_cliente()
    assert avisos == ["Documento inválido"]
    assert bd.q("SELECT COUNT(*) FROM clientes WHERE documento = '1234'") == [(0,)]


def test_cliente_con_telefono_corto_no_se_guarda(panel, bd, monkeypatch):
    avisos = []
    monkeypatch.setattr(QtWidgets.QMessageBox, "warning", staticmethod(lambda *a, **k: avisos.append(a[1])))
    _llenar(panel, "88888888", "12345")
    panel.gestion_clientes.guardar_cliente()
    assert avisos == ["Teléfono inválido"]
    assert bd.q("SELECT COUNT(*) FROM clientes WHERE documento = '88888888'") == [(0,)]
