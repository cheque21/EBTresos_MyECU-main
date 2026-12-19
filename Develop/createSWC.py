import autosar

# =====================================================
# Workspace AUTOSAR
# =====================================================

ws = autosar.workspace("4.2.2")

# =====================================================
# Packages
# =====================================================

dataTypesPkg = ws.createPackage(
"DataTypes",
role="DataType"
)

portIfPkg = ws.createPackage(
"PortInterfaces",
role="PortInterface"
)

componentPkg = ws.createPackage(
"ComponentTypes",
role="ComponentType"
)

# =====================================================
# Base Type
# =====================================================

baseTypes = dataTypesPkg.createSubPackage("BaseTypes")

baseTypes.createSwBaseType(
"uint16",
16,
nativeDeclaration="uint16"
)

# =====================================================
# Sender Receiver Interface
# =====================================================

brakePositionInterface = portIfPkg.createSenderReceiverInterface(
"BrakePosition_I",
autosar.element.DataElement(
"BrakePosition",
"/DataTypes/BaseTypes/uint16"
)
)

# =====================================================
# BrakeController SWC
# =====================================================

swc = componentPkg.createApplicationSoftwareComponent(
"BrakeController"
)

# =====================================================
# Ports
# =====================================================

swc.createProvidePort(
"BrakePosition_PPort",
"BrakePosition_I"
)

swc.createRequirePort(
"BrakePosition_RPort",
"BrakePosition_I"
)

# =====================================================
# Internal Behavior
# =====================================================

behavior = swc.behavior

runnable = behavior.createRunnable(
"BrakeRunnable"
)

# =====================================================
# Data Access
# =====================================================

behavior._createSendReceivePoint(
swc.requirePorts[0],
brakePositionInterface.dataElements[0],
runnable
)

behavior._createSendReceivePoint(
swc.providePorts[0],
brakePositionInterface.dataElements[0],
runnable
)

# =====================================================
# Timing Event
# =====================================================

behavior.createTimerEvent(
"BrakeRunnable",
period=10
)

# Save the controller component independently.
ws.saveXML("BrakeController.arxml")

# =====================================================
# BrakeSensor SWC
# =====================================================

sensorSwc = componentPkg.createApplicationSoftwareComponent(
"BrakeSensor"
)

sensorSwc.createProvidePort(
"BrakePosition_PPort",
"BrakePosition_I"
)

sensorBehavior = sensorSwc.behavior

sensorRunnable = sensorBehavior.createRunnable(
"BrakeSensorRunnable"
)

sensorBehavior._createSendReceivePoint(
sensorSwc.providePorts[0],
brakePositionInterface.dataElements[0],
sensorRunnable
)

sensorBehavior.createTimerEvent(
"BrakeSensorRunnable",
period=10
)

# =====================================================
# System Composition
# =====================================================

brakeSystem = componentPkg.createCompositionComponent(
"BrakeSystem"
)

brakeSystem.createComponentPrototype(
"/ComponentTypes/BrakeSensor",
"BrakeSensor"
)

brakeSystem.createComponentPrototype(
"/ComponentTypes/BrakeController",
"BrakeController"
)

brakeSystem.createConnector(
"BrakeSensor/BrakePosition_PPort",
"BrakeController/BrakePosition_RPort"
)

# =====================================================
# Save ARXML
# =====================================================

ws.saveXML("BrakeSystem.arxml")

print("===================================")
print("SWC generado correctamente")
print("Archivo: BrakeController.arxml")
print("Archivo: BrakeSystem.arxml")
print("SWC: BrakeController")
print("Runnable: BrakeRunnable")
print("SWC: BrakeSensor")
print("Runnable: BrakeSensorRunnable")
print("Composition: BrakeSystem")
print("Connector: BrakeSensor -> BrakeController")
print("Interface: BrakePosition_I")
print("===================================")