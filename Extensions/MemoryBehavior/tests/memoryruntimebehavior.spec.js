// @ts-check
describe('gdjs.MemoryRuntimeBehavior', () => {
  const memoryBehaviorName = 'Memory';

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
          name: memoryBehaviorName,
          type: 'MemoryBehavior::MemoryBehavior',
          ...behaviorProperties,
        },
      ],
      variables: [],
      effects: [],
    });

    runtimeScene.addObject(object);
    return object;
  }

  it('can add, check, and remove memories', () => {
    const object = createObject({});
    const behavior = object.getBehavior(memoryBehaviorName);

    behavior.addMemory('lastPlayerPosition', new gdjs.Variable({type: 'structure', children: [{name: 'x', type: 'number', value: 100}, {name: 'y', type: 'number', value: 200}]}));
    expect(behavior.hasMemory('lastPlayerPosition')).to.be(true);
    expect(behavior.getMemory('lastPlayerPosition').getChild('x').getAsNumber()).to.be(100);
    expect(behavior.getMemory('lastPlayerPosition').getChild('y').getAsNumber()).to.be(200);

    behavior.removeMemory('lastPlayerPosition');
    expect(behavior.hasMemory('lastPlayerPosition')).to.be(false);
  });
});
