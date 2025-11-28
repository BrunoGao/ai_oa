<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'axis',
    backgroundColor: 'rgba(255, 255, 255, 0.95)',
    borderColor: '#e5e7eb',
    borderWidth: 1,
    textStyle: {
      color: '#374151'
    }
  },
  legend: {
    top: '5%',
    right: '5%',
    textStyle: {
      color: '#6b7280'
    }
  },
  grid: {
    left: '3%',
    right: '4%',
    bottom: '3%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    boundaryGap: false,
    data: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'],
    axisLine: {
      lineStyle: {
        color: '#e5e7eb'
      }
    },
    axisLabel: {
      color: '#6b7280'
    }
  },
  yAxis: {
    type: 'value',
    axisLine: {
      show: false
    },
    axisTick: {
      show: false
    },
    splitLine: {
      lineStyle: {
        color: '#f3f4f6',
        type: 'dashed'
      }
    },
    axisLabel: {
      color: '#6b7280'
    }
  },
  series: [
    {
      name: 'Completed',
      type: 'line',
      smooth: true,
      data: [5, 8, 12, 15, 18, 22, 25, 28, 32],
      lineStyle: {
        color: '#22C55E',
        width: 3
      },
      itemStyle: {
        color: '#22C55E'
      },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(34, 197, 94, 0.3)'
            },
            {
              offset: 1,
              color: 'rgba(34, 197, 94, 0.05)'
            }
          ]
        }
      }
    },
    {
      name: 'In Progress',
      type: 'line',
      smooth: true,
      data: [3, 5, 7, 9, 11, 13, 15, 16, 18],
      lineStyle: {
        color: '#6366F1',
        width: 3
      },
      itemStyle: {
        color: '#6366F1'
      },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(99, 102, 241, 0.3)'
            },
            {
              offset: 1,
              color: 'rgba(99, 102, 241, 0.05)'
            }
          ]
        }
      }
    },
    {
      name: 'Planned',
      type: 'line',
      smooth: true,
      data: [2, 4, 5, 7, 8, 10, 12, 14, 15],
      lineStyle: {
        color: '#F97316',
        width: 3
      },
      itemStyle: {
        color: '#F97316'
      },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(249, 115, 22, 0.3)'
            },
            {
              offset: 1,
              color: 'rgba(249, 115, 22, 0.05)'
            }
          ]
        }
      }
    }
  ]
}))
</script>
