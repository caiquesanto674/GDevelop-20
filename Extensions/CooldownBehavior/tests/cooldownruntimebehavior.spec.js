// @ts-check
describe('gdjs.CooldownRuntimeBehavior', () => {
  const cooldownBehaviorName = 'Cooldown';

  /** @type {gdjs.RuntimeGame} */
  let runtimeGame;
  /** @type {gdjs.RuntimeScene} */
  let runtimeScene;
  beforeEach(() => {
    runtimeGame = gdjs.getPixiRuntimeGame({
      propertiesOverrides: { windowHeight: 1000, windowWidth: 1000 },
    });
    runtimeScene = new gdjs.RuntimeScene(runtimeGame);
    runtimeScene.loadFromScene({
      sceneData: {
        layers: [
          {
            name: '',
            visibility: true,
            cameras: [],
            effects: [],
            ambientLightColorR: 127,
            ambientLightColorB: 127,
            ambientLightColorG: 127,
            isLightingLayer: false,
            followBaseLayerCamera: false,
          },
        ],
        variables: [],
        r: 0,
        v: 0,
        b: 0,
        mangledName: 'Scene1',
        name: 'Scene1',
        stopSoundsOnStartup: false,
        title: '',
        behaviorsSharedData: [],
        objects: [],
        instances: [],
        usedResources: [],
        uiSettings: {
          grid: false,
          gridType: 'rectangular',
          gridWidth: 10,
          gridHeight: 10,
          gridDepth: 10,
          gridOffsetX: 0,
          gridOffsetY: 0,
          gridOffsetZ: 0,
          gridColor: 0,
          gridAlpha: 1,
          snap: false,
        },
      },
      usedExtensionsWithVariablesData: [],
    });
  });

  function createObject(behaviorProperties) {
    const object = new gdjs.TestRuntimeObject(runtimeScene, {
      name: 'obj1',
      type: '',
      behaviors: [
        {
          name: cooldownBehaviorName,
          type: 'CooldownBehavior::CooldownBehavior',
          // @ts-ignore - properties are not typed
          duration: 1,
          turnBased: false,
          ...behaviorProperties,
        },
      ],
      variables: [],
      effects: [],
    });

    runtimeScene.addObject(object);
    return object;
  }

  it('can start and stop a time-based cooldown', () => {
    const object = createObject({ duration: 1, turnBased: false });
    const behavior = object.getBehavior(cooldownBehaviorName);

    behavior.startCooldown(runtimeScene);
    expect(behavior.isCooldownActive()).to.be(true);

    runtimeScene.renderAndStep(500);
    expect(behavior.isCooldownActive()).to.be(true);

    runtimeScene.renderAndStep(500);
    expect(behavior.isCooldownActive()).to.be(false);

    behavior.startCooldown(runtimeScene);
    expect(behavior.isCooldownActive()).to.be(true);

    behavior.stopCooldown();
    expect(behavior.isCooldownActive()).to.be(false);
  });

  it('can start and stop a turn-based cooldown', () => {
    const object = createObject({ duration: 2, turnBased: true });
    const behavior = object.getBehavior(cooldownBehaviorName);

    behavior.startCooldown(runtimeScene);
    expect(behavior.isCooldownActive()).to.be(true);

    runtimeScene.renderAndStep(1000);
    expect(behavior.isCooldownActive()).to.be(true);

    runtimeScene.getScene().getTimeManager().incrementTurn();
    runtimeScene.renderAndStep(1000);
    expect(behavior.isCooldownActive()).to.be(true);

    runtimeScene.getScene().getTimeManager().incrementTurn();
    runtimeScene.renderAndStep(1000);
    expect(behavior.isCooldownActive()).to.be(false);

    behavior.startCooldown(runtimeScene);
    expect(behavior.isCooldownActive()).to.be(true);

    behavior.stopCooldown();
    expect(behavior.isCooldownActive()).to.be(false);
  });
});
